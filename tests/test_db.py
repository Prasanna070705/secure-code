import pytest

from app import db

F = {"file": "can_handler.c", "function": "can_store_frame", "line": 24, "category": "out-of-bounds",
     "rule": "ECU-R05", "message": "m", "evidence": "e", "fix": None, "source": "llm",
     "confidence": "Medium", "citations": ["can_handler.c:20-30"]}


@pytest.fixture
def con(tmp_path):
    c = db.init_db(tmp_path / "t.sqlite")
    db.create_user(c, "dev1", "pw1", "developer", ["can_handler", "sensor_adc", "uds_parser"])
    db.create_user(c, "lead1", "pw2", "reviewer", ["*"])
    return c


def test_password_roundtrip(con):
    assert db.verify_user(con, "dev1", "pw1")["allowed_paths"] == ["can_handler", "sensor_adc", "uds_parser"]
    assert db.verify_user(con, "dev1", "wrong") is None
    assert db.verify_user(con, "nobody", "pw1") is None


def test_path_traversal_rejected(con):
    dev = db.verify_user(con, "dev1", "pw1")
    lead = db.verify_user(con, "lead1", "pw2")
    assert db.is_allowed(dev, "can_handler.c")
    for bad in ("../../etc/passwd", "/etc/passwd", "uds_parser/../../x", "uds_parser.c/../../../app/db.py"):
        assert not db.is_allowed(dev, bad), bad
        assert not db.is_allowed(lead, bad), bad


def test_dev1_cannot_see_nvm(con):
    assert not db.is_allowed(db.verify_user(con, "dev1", "pw1"), "nvm_storage.c")
    assert db.is_allowed(db.verify_user(con, "lead1", "pw2"), "nvm_storage.c")


def test_fixed_requires_validation(con):
    (fid,) = db.add_findings(con, [F], "lead1")
    with pytest.raises(ValueError):
        db.set_status(con, fid, "fixed", "lead1")
    db.mark_validated(con, fid, True, "ok")
    db.set_status(con, fid, "fixed", "lead1")
    assert db.list_findings(con, status="fixed")[0]["id"] == fid


def test_unknown_status_rejected(con):
    (fid,) = db.add_findings(con, [F], "lead1")
    with pytest.raises(ValueError):
        db.set_status(con, fid, "merged", "lead1")


def test_status_change_audited(con):
    (fid,) = db.add_findings(con, [F], "lead1")
    before = con.execute("select count(*) from audit").fetchone()[0]
    db.set_status(con, fid, "accepted", "lead1")
    assert con.execute("select count(*) from audit").fetchone()[0] == before + 1


def test_findings_roundtrip_citations(con):
    db.add_findings(con, [F], "lead1")
    row = db.list_findings(con, file="can_handler.c")[0]
    assert row["citations"] == ["can_handler.c:20-30"] and row["status"] == "open"


# --- review fixes ---
def test_prefix_needs_name_boundary(con):
    dev = db.verify_user(con, "dev1", "pw1")
    assert db.is_allowed(dev, "can_handler.h")
    assert not db.is_allowed(dev, "can_handler_secret.c")


def test_nul_byte_path_is_rejected_not_raised(con):
    assert not db.is_allowed(db.verify_user(con, "dev1", "pw1"), "can_handler\x00.c")


def test_create_user_does_not_overwrite(con):
    with pytest.raises(ValueError):
        db.create_user(con, "lead1", "x", "developer", [])
    assert db.verify_user(con, "lead1", "pw2")["role"] == "reviewer"


def test_failed_validation_reopens_fixed(con):
    (fid,) = db.add_findings(con, [F], "lead1")
    db.mark_validated(con, fid, True, "ok")
    db.set_status(con, fid, "fixed", "lead1")
    db.mark_validated(con, fid, False, "tests failed")
    assert db.list_findings(con, id=fid)[0]["status"] == "open"


def test_mark_validated_unknown_id(con):
    with pytest.raises(ValueError):
        db.mark_validated(con, 9999, True, "ok")


def test_list_findings_unknown_filter_and_user_scope(con):
    db.add_findings(con, [F, {**F, "file": "nvm_storage.c"}], "lead1")
    with pytest.raises(ValueError):
        db.list_findings(con, stauts="open")
    dev = db.verify_user(con, "dev1", "pw1")
    assert [r["file"] for r in db.list_findings(con, user=dev)] == ["can_handler.c"]


def test_add_findings_skips_invalid_and_tolerates_missing_optional(con):
    minimal = {k: v for k, v in F.items() if k not in ("fix", "rule", "function")}
    ids = db.add_findings(con, [minimal, {**F, "category": "buffer-overflow"}], "lead1")
    assert len(ids) == 1


def test_re_adding_same_finding_returns_existing_id(con):
    (a,) = db.add_findings(con, [F], "lead1")
    db.set_status(con, a, "rejected", "lead1")
    (b,) = db.add_findings(con, [F], "lead1")
    assert a == b and len(db.list_findings(con)) == 1
    assert db.list_findings(con, id=a)[0]["status"] == "rejected"
