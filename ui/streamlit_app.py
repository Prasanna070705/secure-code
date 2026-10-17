"""Engineering UI for Secure Code (secure code debugging and review assistant). Talks only to the local API on 127.0.0.1."""
import html
import os
import sys
from pathlib import Path

import requests
import streamlit as st
import streamlit.components.v1 as components

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ui.glossary import GLOSSARY  # noqa: E402

API = os.environ.get("SECURE_CODE_API_URL", "http://127.0.0.1:8000").rstrip("/")
COOKIE = "scra_session"
SESSION_SECONDS = 8 * 3600  # matches the API token lifetime
ROOT = Path(__file__).resolve().parent.parent
STATUS_LABEL = {"open": "Open", "accepted": "Accepted", "rejected": "Rejected", "fixed": "Fixed"}
CATEGORY_LABEL = {"null-pointer": "Null pointer", "out-of-bounds": "Out-of-bounds access",
                  "resource-leak": "Resource leak", "invalid-state": "Invalid state transition",
                  "integer-overflow": "Integer overflow", "uninitialised-var": "Uninitialised variable",
                  "insecure-api": "Insecure API", "misra": "Coding-rule (MISRA) violation"}
SOURCE_LABEL = {"tool": "found by static analysis", "llm": "found by the AI", "hybrid": "found by tool and AI"}

STATIC = Path(__file__).resolve().parent / "static"
st.set_page_config(page_title="Secure Code", page_icon=str(STATIC / "favicon.png"), layout="wide")
st.logo(str(STATIC / "logo_sidebar.png"), size="large", icon_image=str(STATIC / "logo_icon_light.png"))

st.html("""<style>
/* Palette (user brief): Dusty Denim #6290c3, Frozen Water #c2e7da, Honeydew #f1ffe7, Space Indigo #1a1b41.
   Status lamps keep amber/green/red because their meaning is conventional; every lamp also carries a text label. */
@font-face { font-family: "Inter"; src: url("app/static/Inter-var.woff2") format("woff2"); font-weight: 100 900; }
@font-face { font-family: "Geist"; src: url("app/static/Geist-var.woff2") format("woff2"); font-weight: 100 900; }
/* Typography roles (user brief): headers SF Pro Display Bold (system font on Apple devices, Inter elsewhere),
   menus and body Inter, AI chat Geist Sans, code JetBrains Mono. */
:root { --font-head: "SF Pro Display", -apple-system, BlinkMacSystemFont, "Inter", sans-serif;
        --font-ui: "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
        --font-chat: "Geist", "Inter", sans-serif; --font-code: "JetBrains Mono", ui-monospace, monospace; }
:root { --denim:#6290C3; --frozen:#C2E7DA; --honeydew:#F1FFE7; --indigo:#1A1B41;
        --ink:#1A1B41; --muted:#454770; --line:rgba(26,27,65,.16);
        --amber:#C77F00; --green:#2E8A6A; --red:#B8322A; --blue:#6290C3;
        --glass:rgba(241,255,231,.38); --glass-strong:rgba(241,255,231,.70); }

/* ---- ambient background: drifting light, behind every page ---- */
.stApp { background: var(--honeydew); }
[data-testid="stAppViewContainer"]::before, [data-testid="stAppViewContainer"]::after {
  content: ""; position: fixed; inset: -20vmax; pointer-events: none; z-index: 0; filter: blur(34px); }
[data-testid="stAppViewContainer"]::before {
  background: radial-gradient(22vmax 20vmax at 36% 38%, rgba(194,231,218,1), transparent 68%),
              radial-gradient(20vmax 17vmax at 64% 62%, rgba(98,144,195,.85), transparent 68%),
              radial-gradient(14vmax 12vmax at 50% 45%, rgba(26,27,65,.16), transparent 70%);
  animation: drift-a 18s ease-in-out infinite alternate; }
[data-testid="stAppViewContainer"]::after {
  background: radial-gradient(18vmax 16vmax at 62% 34%, rgba(98,144,195,.70), transparent 68%),
              radial-gradient(22vmax 19vmax at 38% 66%, rgba(194,231,218,1), transparent 68%);
  animation: drift-b 24s ease-in-out infinite alternate; }
@keyframes drift-a { 0% { transform: translate3d(-10%, -6%, 0) rotate(0deg) scale(1); }
                     50% { transform: translate3d(4%, 8%, 0) rotate(12deg) scale(1.12); }
                     100% { transform: translate3d(12%, -4%, 0) rotate(-6deg) scale(.95); } }
@keyframes drift-b { 0% { transform: translate3d(10%, 6%, 0) rotate(0deg) scale(1.05); }
                     50% { transform: translate3d(-6%, -8%, 0) rotate(-14deg) scale(.92); }
                     100% { transform: translate3d(-12%, 5%, 0) rotate(8deg) scale(1.1); } }
[data-testid="stMain"], [data-testid="stHeader"] { position: relative; z-index: 1; background: transparent; }

/* ---- darker menu ---- */
section[data-testid="stSidebar"] { background: var(--indigo); position: relative; z-index: 2; }
section[data-testid="stSidebar"] * { color: var(--honeydew); }
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"]:hover { background: rgba(194,231,218,.10); }
section[data-testid="stSidebar"] a[aria-current="page"] { background: rgba(98,144,195,.30) !important; }

/* ---- frosted surfaces ---- */
.frost, div[data-testid="stVerticalBlockBorderWrapper"]:has(.finding), div[data-testid="stForm"],
div[data-testid="stExpander"] details, div[data-testid="stChatMessage"], div[data-testid="stDataFrame"] {
  background: var(--glass); -webkit-backdrop-filter: blur(22px) saturate(170%); backdrop-filter: blur(22px) saturate(170%);
  border: 1px solid rgba(255,255,255,.85) !important; border-radius: 16px;
  box-shadow: 0 12px 32px -14px rgba(26,27,65,.35), inset 0 1px 0 rgba(255,255,255,.9), inset 0 -1px 0 rgba(98,144,195,.18); }

/* ---- frosted buttons ---- */
button[data-testid^="stBaseButton"], div[data-testid="stSegmentedControl"] button, div[data-testid="stButtonGroup"] button {
  background: rgba(241,255,231,.30) !important; color: var(--ink) !important;
  -webkit-backdrop-filter: blur(14px) saturate(180%); backdrop-filter: blur(14px) saturate(180%);
  border: 1px solid rgba(255,255,255,.9) !important; border-radius: 10px !important;
  box-shadow: 0 4px 14px -6px rgba(26,27,65,.35), inset 0 1px 0 rgba(255,255,255,.7);
  transition: transform .18s cubic-bezier(.2,.8,.2,1), box-shadow .18s, background .18s; }
button[data-testid^="stBaseButton"]:hover:not(:disabled) {
  background: rgba(194,231,218,.70) !important; transform: translateY(-1px);
  box-shadow: 0 8px 20px -8px rgba(26,27,65,.40), inset 0 1px 0 rgba(255,255,255,.8); }
button[data-testid^="stBaseButton"]:active:not(:disabled) { transform: translateY(0); }
button[data-testid*="primary" i] { background: rgba(98,144,195,.62) !important; font-weight: 600; }
button[data-testid*="primary" i]:hover:not(:disabled) { background: rgba(98,144,195,.88) !important; }
div[data-testid="stSegmentedControl"] button[aria-checked="true"], div[data-testid="stButtonGroup"] button[aria-checked="true"],
div[data-testid="stButtonGroup"] button[kind*="Active"] {
  background: rgba(98,144,195,.62) !important; font-weight: 600; }
button[data-testid^="stBaseButton"]:disabled { opacity: .55; box-shadow: none; }
section[data-testid="stSidebar"] button[data-testid^="stBaseButton"] {
  background: rgba(241,255,231,.10) !important; color: var(--honeydew) !important;
  border: 1px solid rgba(241,255,231,.28) !important; box-shadow: 0 4px 14px -6px rgba(0,0,0,.6); }
section[data-testid="stSidebar"] button[data-testid^="stBaseButton"]:hover { background: rgba(241,255,231,.18) !important; }

/* ---- typography roles ---- */
html, body, .stApp, [data-testid="stMarkdownContainer"], input, textarea, button { font-family: var(--font-ui); }
h1, h2, h3, h4, .f-cat { font-family: var(--font-head) !important; letter-spacing: -0.015em; }
h1 { font-weight: 700 !important; } h2, h3, h4 { font-weight: 600 !important; }
section[data-testid="stSidebar"] { font-family: var(--font-ui); }
/* icons are a ligature font: never let a text font rule reach them */
[data-testid="stIconMaterial"], span.material-symbols-rounded, [class*="material-symbols"] {
  font-family: "Material Symbols Rounded" !important; }
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"] span { font-weight: 500; }

/* Main headers: Frozen Water on a Space Indigo band */
.pagehead { background: rgba(26,27,65,.90); -webkit-backdrop-filter: blur(18px) saturate(140%);
            backdrop-filter: blur(18px) saturate(140%); border: 1px solid rgba(194,231,218,.18);
            border-radius: 18px; padding: 1.35rem 1.6rem 1.25rem; margin: 0 0 1.4rem;
            box-shadow: 0 14px 36px -18px rgba(26,27,65,.55); }
.pagehead h1 { color: var(--frozen) !important; font-size: 2.35rem; line-height: 1.1; margin: 0 0 .45rem; padding: 0; }
.pagehead p { color: rgba(241,255,231,.86); font-size: 1.05rem; max-width: 72ch; margin: 0; }

/* AI chat bubbles: Geist Sans, Space Indigo text on frosted Frozen Water */
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
  background: rgba(194,231,218,.55) !important; -webkit-backdrop-filter: blur(18px) saturate(160%);
  backdrop-filter: blur(18px) saturate(160%); }
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stMarkdownContainer"],
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) p { font-family: var(--font-chat); color: var(--ink); }

/* Code windows: JetBrains Mono, custom syntax colours on translucent Space Indigo */
div[data-testid="stCode"] pre, div[data-testid="stCodeBlock"] pre, pre:has(> code) {
  background: rgba(26,27,65,.88) !important; -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px);
  border: 1px solid rgba(194,231,218,.20); border-radius: 12px; }
div[data-testid="stCode"] pre, div[data-testid="stCode"] code, pre code { font-family: var(--font-code) !important; color: #F1FFE7 !important; }
pre code .token.keyword, pre code .token.important { color: #C2E7DA !important; font-weight: 600; }
pre code .token.function, pre code .token.class-name { color: #8FB3DC !important; }
pre code .token.string, pre code .token.char { color: #D9F7C8 !important; }
pre code .token.number, pre code .token.boolean, pre code .token.constant { color: #F2C879 !important; }
pre code .token.comment { color: #8A8CB8 !important; font-style: italic; }
pre code .token.operator, pre code .token.punctuation { color: #B9BBD8 !important; }
pre code .token.macro, pre code .token.directive, pre code .token.property { color: #9EC1E6 !important; }

/* ---- type and content ---- */
.block-container { max-width: 1120px; padding-top: 2.2rem; }
h1 { font-weight: 700; letter-spacing: -0.01em; color: var(--ink); }
.lede { color: var(--muted); font-size: 1.08rem; max-width: 70ch; margin: -0.4rem 0 1.2rem; }
.notice { display: flex; gap: .6rem; align-items: baseline; padding: .65rem .95rem; color: var(--ink);
          font-size: .95rem; margin-bottom: 1.4rem; max-width: 75ch; }
.notice i { flex: none; width: .65rem; height: .65rem; border-radius: 50%; background: var(--denim); transform: translateY(.05rem); }
.finding { padding: .1rem 0; }
.lamp-open { --lamp: var(--amber); } .lamp-accepted { --lamp: var(--denim); }
.lamp-rejected { --lamp: #8A8CA6; } .lamp-fixed { --lamp: var(--green); }
.f-top { display: flex; flex-wrap: wrap; gap: .4rem 1rem; align-items: baseline; }
.f-loc { font-family: var(--font-code); font-size: .92rem; color: var(--ink); }
.f-cat { font-weight: 700; font-size: 1.08rem; }
.f-meta { color: var(--muted); font-size: .9rem; }
.f-msg { margin: .35rem 0 0; max-width: 85ch; }
.status { display: inline-flex; align-items: center; gap: .4rem; font-weight: 600; font-size: .88rem;
          padding: .1rem .6rem .1rem .45rem; border-radius: 999px; color: var(--ink);
          background: color-mix(in srgb, var(--lamp) 16%, var(--honeydew)); border: 1px solid color-mix(in srgb, var(--lamp) 45%, var(--honeydew)); }
.status i { width: .7rem; height: .7rem; border-radius: 50%; background: var(--lamp); display: inline-block;
            box-shadow: 0 0 0 3px color-mix(in srgb, var(--lamp) 22%, transparent); }
.gauge { display: inline-flex; gap: 3px; vertical-align: middle; margin-right: .35rem; }
.gauge b { width: 9px; height: 14px; background: rgba(26,27,65,.14); display: inline-block; border-radius: 2px; }
.g3 b { background: var(--green); } .g2 b:nth-child(-n+2) { background: var(--amber); }
.g1 b:first-child { background: var(--red); }
.check { display: flex; gap: .5rem; align-items: center; margin: .15rem 0; }
.readiness { padding: .6rem 1rem; margin-bottom: 1.2rem; max-width: 720px; }
.readiness .check { padding: .3rem 0; } .readiness b { font-weight: 600; min-width: 14rem; } .readiness span { color: var(--muted); }
.check i { width: .75rem; height: .75rem; border-radius: 50%; display: inline-block; }
.pass i { background: var(--green); } .fail i { background: var(--red); } .skip i { background: #A9ABBF; }
.warn i { background: var(--amber); }
dl.gloss { margin: 0; } dl.gloss dt { font-weight: 600; margin-top: .9rem; }
dl.gloss dd { margin: .15rem 0 0; color: var(--muted); max-width: 75ch; }
code, pre, .f-loc { font-variant-ligatures: none; font-feature-settings: "liga" 0, "calt" 0; }
::selection { background: rgba(98,144,195,.30); color: var(--ink); }
:focus-visible { outline: 2px solid var(--denim); outline-offset: 2px; }
.f-loc, .f-meta, [data-testid="stMetricValue"] { font-variant-numeric: tabular-nums; }

/* ---- accessibility and layout fixes from the critique ---- */
input::placeholder, textarea::placeholder { color: #4F5470 !important; opacity: 1 !important; }
.f-msg { max-width: 72ch; }
.pagehead p { max-width: 68ch; }
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] { max-width: 75ch; }
.pagehead { background: rgba(26,27,65,.96) !important; }
h2.file-head { font-size: 1.15rem; margin: 1.4rem 0 .4rem; font-family: var(--font-code) !important; font-weight: 600 !important; }
h2.file-head span { font-family: var(--font-ui); font-size: .8rem; font-weight: 600; color: var(--ink);
  background: rgba(98,144,195,.22); border-radius: 999px; padding: .1rem .5rem; margin-left: .4rem; vertical-align: middle; }
.journey { display: flex; align-items: stretch; gap: .6rem; flex-wrap: wrap; margin: .2rem 0 1rem; }
.journey .stage { flex: 1 1 10rem; padding: .9rem 1rem; display: flex; flex-direction: column; gap: .15rem; }
.journey .stage b { font-family: var(--font-head); font-size: 2.2rem; line-height: 1; color: var(--ink); font-variant-numeric: tabular-nums; }
.journey .stage span { font-weight: 600; } .journey .stage small { color: var(--muted); }
[class*="compiler-file-row"] [data-testid="stHorizontalBlock"] { flex-direction: row !important; flex-wrap: nowrap !important; align-items: center; }
[class*="compiler-file-row"] [data-testid="stColumn"], [class*="compiler-file-row"] [data-testid="column"] { min-width: 0 !important; box-sizing: border-box; }
[class*="compiler-file-row"] [data-testid="stColumn"]:first-child, [class*="compiler-file-row"] [data-testid="column"]:first-child { flex: 1 1 0 !important; width: auto !important; }
[class*="compiler-file-row"] [data-testid="stColumn"]:last-child, [class*="compiler-file-row"] [data-testid="column"]:last-child { flex: 0 0 132px !important; width: 132px !important; }
[class*="compiler-editor-"] textarea { font-family: var(--font-code) !important; line-height: 1.5; }

/* ---- sign-in page ---- */
.signin-brand { text-align: center; margin: 5vh auto 1.4rem; max-width: 34rem; }
.signin-logo { width: 112px; height: 112px; display: block; margin: 0 auto .6rem; }
.c-logo { height: 1.55em; width: 1.55em; vertical-align: -0.42em; margin: 0 .08em; }
[data-testid="stSidebarHeader"] img, [data-testid="stLogo"] { height: 2.6rem !important; max-height: 2.6rem !important; }
.signin-brand h1 { font-size: 2.6rem; line-height: 1.08; margin: 0 0 .5rem; color: var(--ink) !important; }
.signin-brand p { color: var(--muted); font-size: 1.05rem; margin: 0; }
.signin-foot { color: var(--muted); font-size: .92rem; text-align: center; margin-top: .9rem; }
.signin-foot b { color: var(--ink); }

@media (max-width: 640px) { .readiness .check { display: grid; grid-template-columns: auto 1fr; column-gap: .5rem; }
  .readiness b { min-width: 0; } .readiness .check span { grid-column: 2; font-size: .9rem; }
  .block-container { padding-top: 1.2rem; } .signin-brand { margin-top: 3vh; } .signin-brand h1 { font-size: 2rem; } }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; } }
</style>""")


# ---------- API access ----------
def call(method: str, path: str, quiet: bool = False, **kw):
    headers = {"Authorization": f"Bearer {st.session_state['token']}"} if "token" in st.session_state else {}
    try:
        r = requests.request(method, API + path, headers=headers, timeout=900, **kw)
    except requests.ConnectionError:
        if not quiet:
            st.error("The assistant's backend is not running. Open a terminal in the project folder and run "
                     "`make api`, then reload this page.")
        return None
    if r.status_code == 401 and "token" in st.session_state:
        end_session("Your session ended. Please sign in again.")
        return None
    if r.status_code >= 400:
        if not quiet:
            detail = r.json().get("detail", r.text) if r.headers.get("content-type", "").startswith("application/json") else r.text
            hints = {403: "You don't have access to that file.", 503: "The local AI is not available."}
            st.error(f"{hints.get(r.status_code, 'That did not work.')} {detail}")
        return None
    return r.json()


# ---------- remembered sign-in ----------
# ponytail: the session token lives in a SameSite=Strict cookie readable by page scripts (not HttpOnly, which
# Streamlit cannot set). Acceptable for a local demo because all model/code text is HTML-escaped; a production
# deployment would put an auth proxy in front that issues HttpOnly cookies.
def _write_cookie(value: str, max_age: int):
    components.html(f"<script>window.parent.document.cookie = '{COOKIE}={value}; path=/; "
                    f"max-age={max_age}; SameSite=Strict';</script>", height=0)


def end_session(message: str):
    """Forget the user in this tab and in the browser cookie; the API token is revoked by the caller."""
    st.session_state.clear()
    st.session_state.update(signed_out=True, cookie_action="clear", flash_signin=message)


def restore_session():
    """On a fresh page load, sign back in from the remembered cookie if the API still accepts it."""
    if "token" in st.session_state or st.session_state.get("signed_out"):
        return
    token = st.context.cookies.get(COOKIE)
    if not token:
        return
    st.session_state["token"] = token
    me = call("GET", "/me", quiet=True)
    if me:
        st.session_state.update(username=me["username"], role=me["role"])
    else:  # expired, revoked, or the API was restarted
        st.session_state.clear()
        st.session_state.update(signed_out=True, cookie_action="clear")


def header(title: str, lede: str):
    st.html(f'<div class="pagehead"><h1>{html.escape(title)}</h1><p>{lede}</p></div>')


def notice():
    """The 'drafts' principle, shown in full once per session so it is read rather than tuned out."""
    if st.session_state.get("notice_seen"):
        return
    st.session_state["notice_seen"] = True
    st.html('<div class="notice frost"><i></i><span>AI suggestions are drafts. A qualified reviewer makes every final decision, '
            'and no fix counts until it builds, passes a re-scan and passes the unit tests.</span></div>')


def gauge(conf: str) -> str:
    n = {"High": 3, "Medium": 2, "Low": 1}.get(conf, 1)
    return f'<span class="gauge g{n}"><b></b><b></b><b></b></span>{conf} confidence'


def lamp(status: str) -> str:
    return f'<span class="status lamp-{status}"><i></i>{STATUS_LABEL[status]}</span>'


# ---------- shared finding view ----------
@st.cache_data(ttl=600, show_spinner=False)
def rules_text(token: str) -> dict:
    return call("GET", "/rules", quiet=True) or {}


def source_lines(file: str) -> list[str]:
    cache = st.session_state.setdefault("src_cache", {})
    if file not in cache:
        cache[file] = (call("GET", "/source", quiet=True, params={"file": file}) or {}).get("lines", [])
    return cache[file]


def render_finding(f: dict, actions: bool = True):
    with st.container(border=True):
        _render_finding(f, actions)


def _render_finding(f: dict, actions: bool):
    e = html.escape  # finding text comes from tools and the AI: never render it as HTML
    st.html(f"""<div class="finding lamp-{f['status']}">
      <div class="f-top">{lamp(f['status'])}<span class="f-cat">{e(CATEGORY_LABEL.get(f['category'], f['category']))}</span>
        <span class="f-loc">{e(f['file'])}:{f['line']}{' in ' + e(f['function']) + '()' if f['function'] else ''}</span></div>
      <div class="f-meta">{gauge(f['confidence'])}, {SOURCE_LABEL.get(f['source'], f['source'])}{
        ', breaks rule ' + e(f['rule']) if f['rule'] else ''}</div>
      <p class="f-msg">{e(f['message'] or f['evidence'])}</p></div>""")
    with st.expander("Evidence, rule and suggested fix"):
        lines = source_lines(f["file"])
        if lines:
            lo, hi = max(1, f["line"] - 4), min(len(lines), f["line"] + 4)
            st.caption(f"Code around line {f['line']} (the line is marked with >)")
            st.code("\n".join(f"{'>' if n == f['line'] else ' '} {n:>4}  {lines[n - 1]}" for n in range(lo, hi + 1)),
                    language="c")
        st.caption("Evidence from the tools / AI")
        st.text(f["evidence"])
        if f["rule"]:
            rule = rules_text(st.session_state.get("token", "")).get(f["rule"])
            if rule:
                st.caption(f"Internal guideline {f['rule']}")
                body = rule.split("\n", 1)[1] if "\n" in rule else rule
                st.markdown(body.replace("\nCategory:", "  \nCategory:").replace("\nRationale:", "  \nRationale:")
                            .replace("\nCompliant example:", "  \n**Compliant example:**"))
        if f["fix"]:
            st.caption("Suggested fix (not applied until checked and approved)")
            st.code(f["fix"], language="c")
        if f.get("validation_log"):
            st.caption("Last fix-check log")
            st.code(f["validation_log"][-1500:], language="text")
    if actions:
        finding_actions(f)
        if Path(f["file"]).suffix == ".c" and st.session_state.get("role") == "reviewer":
            if st.button("Open compiler", key=f"compiler_open::{f['id']}",
                         help="Open the complete source file with this finding selected and highlighted."):
                st.session_state["compiler_file"] = f["file"]
                st.session_state[f"compiler_requested_focus::{f['file']}"] = f["id"]
                st.session_state[f"compiler_requested_source::{f['file']}"] = True
                st.session_state.pop(f"compiler_result::{f['file']}", None)
                st.rerun()


def mark_fixed(f: dict, key: str):
    if st.button("Mark as fixed", key=key, type="primary", icon=":material/task_alt:"):
        if call("POST", f"/findings/{f['id']}/status", json={"status": "fixed"}):
            st.session_state["flash"] = f"Marked {f['file']}:{f['line']} as fixed. It is now in the report."
            st.rerun()


def fix_result(f: dict, res: dict):
    """The four-step ladder of the last fix check; it stays on screen until the next check."""
    steps = [("applied", "Fix applied to a temporary copy"), ("compiled", "Code builds"),
             ("scan_clean", "Problem gone on re-scan"), ("tests_passed", "Unit tests pass")]
    failed_before = False
    for key, label in steps:
        cls = "skip" if failed_before else ("pass" if res[key] else "fail")
        note = " (not run)" if cls == "skip" else ""
        if key == "scan_clean" and cls == "pass" and not res.get("scan_verifiable", True):
            cls, note = "warn", (": the tools never flagged this AI-only finding, so the re-scan cannot "
                                 "confirm it. Read the change yourself before marking it fixed.")
        st.html(f'<div class="check {cls}"><i></i>{label}{note}</div>')
        failed_before = failed_before or not res[key]
    if not res["ok"]:
        st.warning("The fix did not pass. Check the log, adjust the fix and run the check again.")
    else:
        st.success("All checks passed." if res.get("scan_verifiable", True)
                   else "It builds and the tests pass. Read the change, then mark it fixed if it is right.")
        if f["status"] != "fixed":
            mark_fixed(f, key=f"mfx{f['id']}")
    with st.expander("Build, re-scan and test log"):
        st.code(res["log"][-2000:], language="text")


def finding_actions(f: dict):
    fid = f["id"]
    res = st.session_state.get(f"val{fid}")
    row = st.container(horizontal=True, gap="small")
    if row.button("Accept", key=f"acc{fid}", disabled=f["status"] == "accepted",
                  help="It's a real problem that should be fixed."):
        if call("POST", f"/findings/{fid}/status", json={"status": "accepted"}):
            st.session_state["flash"] = f"Accepted {f['file']}:{f['line']}. Find it under Accepted or All."
            st.rerun()
    if row.button("Reject", key=f"rej{fid}", disabled=f["status"] == "rejected",
                  help="It's a false alarm. The decision is recorded in the activity log."):
        if call("POST", f"/findings/{fid}/status", json={"status": "rejected"}):
            st.session_state["flash"] = f"Rejected {f['file']}:{f['line']} as a false alarm. Find it under Rejected or All."
            st.rerun()
    if f["validated"] and f["status"] != "fixed" and not res:
        with row:
            mark_fixed(f, key=f"fix{fid}")
    if st.session_state.get("role") != "reviewer":
        st.caption("A reviewer checks a fix (build, re-scan and unit tests in a sandbox) before it can be marked fixed.")
        return
    if f["status"] != "fixed" and not f["validated"]:
        st.caption("Mark as fixed becomes available once a fix check below passes.")
    with st.expander("Check a fix for this finding", expanded=res is not None):
        st.caption("The fix is tried in a temporary copy. Your code is never changed. It must build, the problem must "
                   "disappear on a re-scan, and all unit tests must pass.")
        lines = source_lines(f["file"])
        current = lines[f["line"] - 1] if 0 < f["line"] <= len(lines) else ""
        original = st.text_area("Code to replace (copied exactly from the file)", value=current, key=f"o{fid}",
                                help="Must appear exactly once in the file. Include more lines if it is not unique.")
        replacement = st.text_area("Replace it with", value=f["fix"] or "", key=f"r{fid}")
        if st.button("Run fix check", key=f"v{fid}", type="primary"):
            with st.spinner("Building, re-scanning and testing in a temporary copy..."):
                out = call("POST", f"/findings/{fid}/validate", json={"original": original, "replacement": replacement})
            if out:
                st.session_state[f"val{fid}"] = out
                st.rerun()  # reload the finding so its new validated state enables Mark as fixed
        if res:
            fix_result(f, res)


# ---------- pages ----------
def readiness_lamps():
    h = call("GET", "/health", quiet=True)
    model = h["llm_name"] if h else "qwen2.5-coder:7b"
    checks = [("Backend service", bool(h), "Start it in a terminal: make api"),
              ("Local AI server (Ollama)", bool(h and h["ollama"]), "Open the Ollama app, or run: ollama serve"),
              ("AI model downloaded", bool(h and h["llm_model"]), f"Download it once: ollama pull {model}"),
              ("Search model downloaded", bool(h and h["embed_model"]), "Download it once: ollama pull nomic-embed-text")]
    st.html('<div class="readiness frost">' + "".join(
        f'<div class="check {"pass" if ok else "fail"}"><i></i><b>{name}</b>'
        f'<span>{"Ready" if ok else html.escape(fix)}</span></div>' for name, ok, fix in checks) + "</div>")


def page_signin():
    """Dedicated sign-in screen. Any page opened while signed out lands here, then on that page after sign-in."""
    st.html('<div class="signin-brand"><img class="signin-logo" src="app/static/logo_mark_indigo.svg" alt="">'
            "<h1>Secure Code</h1><p>Debugging and review assistant for car-ECU "
            '<img class="c-logo" src="app/static/c_logo.png" alt="C"> code.</p></div>')
    _, mid, _ = st.columns([1, 1.25, 1])
    with mid:
        if "flash_signin" in st.session_state:
            st.info(st.session_state.pop("flash_signin"))
        with st.form("login"):
            st.markdown("**Sign in**")
            u = st.text_input("Username", placeholder="dev1 or lead1")
            p = st.text_input("Password", type="password")
            if st.form_submit_button("Sign in", type="primary", use_container_width=True, icon=":material/login:"):
                res = call("POST", "/login", json={"username": u, "password": p})
                if res:
                    st.session_state.clear()
                    st.session_state.update(token=res["token"], username=res["username"], role=res["role"],
                                            cookie_action="set")
                    st.rerun()
        st.html('<p class="signin-foot">Demo accounts: <b>dev1</b> / dev1pass (developer, three modules) and '
                "<b>lead1</b> / lead1pass (reviewer, everything).</p>")
        readiness_lamps()
        st.page_link(PAGE["glossary"], label="New to these terms? Read the glossary", icon=":material/menu_book:")


def page_start():
    header("Secure Code",
           "Helps engineers understand, debug and review car-ECU C code. Everything runs on this computer: "
           "the code, the AI model and the search index never leave it.")
    readiness_lamps()
    st.markdown("## " + "How to use it")
    st.markdown("""
1. **Review a file.** Static-analysis tools and the local AI check it, and each problem becomes a *finding*.
2. **Decide on each finding** on the Findings page: accept it, reject it as a false alarm, or check a fix.
3. **Export the report** of approved findings for the team's workflow.

You can also **ask questions about the code** in plain English, or **paste a build log** to have compiler
warnings explained. Unfamiliar word? Every term is explained on the **Glossary** page.""")
    st.caption(f"Signed in as {st.session_state.get('username')}: a developer sees only their modules; "
               "a reviewer sees everything.")


def page_ask():
    header("Ask about the code", "Ask in plain English. Answers come only from the indexed code and the internal "
           "coding guideline, with a reference to each source. If the answer isn't there, it says so. "
           "You can follow up, for example \"explain that more simply\"; the last three exchanges are remembered "
           "until you clear the conversation or sign out.")
    notice()
    hist = st.session_state.setdefault("chat", [])
    if not hist:
        st.info("Try: *How is the vehicle speed decoded from the CAN frame?* or *Which rule covers switch statements?*")
    elif st.button("Clear conversation", icon=":material/restart_alt:",
                   help="Start a new conversation. The assistant forgets the earlier questions."):
        hist.clear()
        st.rerun()
    for m in hist:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
            for s in m.get("sources", []):
                with st.expander(f"Source: {s['id']}"):
                    st.code(s["text"], language="c" if s["kind"] == "code" else "markdown")
    q = st.chat_input("Ask a question about the code...")
    if q:
        # Earlier question/answer pairs, so follow-ups like "explain that more simply" have context.
        pairs = [{"question": a["content"], "answer": b["content"]} for a, b in zip(hist, hist[1:])
                 if a["role"] == "user" and b["role"] == "assistant"]  # a failed question has no answer and is skipped
        hist.append({"role": "user", "content": q})
        with st.spinner("Searching the code and asking the local AI..."):
            res = call("POST", "/ask", json={"question": q, "history": pairs[-3:]})
        if res:
            hist.append({"role": "assistant", "content": res["answer"], "sources": res["sources"]})
        st.rerun()


def page_review():
    header("Review a file", "Run the code checkers and the local AI on one file. Each problem found becomes a "
           "finding that you can accept, reject or fix on the Findings page.")
    notice()
    files = [f for f in (call("GET", "/files") or []) if f.endswith(".c")]
    if not files:
        st.info("No files available. Sign in first, or ask a reviewer for access.")
        return
    file = st.selectbox("File", files, help="Only files your account may access are listed.")
    mode = st.radio("How to check it", ["hybrid", "tools", "llm"], horizontal=True,
                    format_func={"hybrid": "Tools and AI (recommended)", "tools": "Tools only (seconds)",
                                 "llm": "AI only"}.get,
                    captions=["Most complete. About 1 minute per file.", "Static analysis and compiler warnings.",
                              "The AI reads each function."],
                    help="Hybrid combines the tools' certainty with the AI's understanding. When both agree, "
                         "the finding gets High confidence.")
    if st.button("Review this file", type="primary"):
        with st.spinner(f"Reviewing {file}. The local AI reads each function, which can take a minute..."):
            res = call("POST", "/review", json={"file": file, "mode": mode})
        if res is not None:
            st.session_state["last_review"] = res
            st.session_state.pop("src_cache", None)
    res = st.session_state.get("last_review")
    if res is not None:
        if not res:
            st.success("No problems found in this file.")
        else:
            counts = {c: sum(1 for f in res if f["confidence"] == c) for c in ("High", "Medium", "Low")}
            st.success(f"{len(res)} findings saved: {counts['High']} high, {counts['Medium']} medium and "
                       f"{counts['Low']} low confidence. Accept, reject or check a fix for each on the Findings page.")
            if st.button(f"Decide on {file}'s findings", type="primary", icon=":material/fact_check:"):
                st.session_state["findings_file"] = file
                st.switch_page(PAGE["findings"])
            for f in res:
                render_finding(f, actions=False)
    st.divider()
    st.markdown("## " + "Explain this file")
    st.caption("A plain-language summary: what the code does, its control flow, which other code it uses, and risky spots.")
    src = call("GET", "/source", quiet=True, params={"file": file}) or {"functions": []}
    target = st.selectbox("Explain", ["The whole file"] + [f["name"] for f in src["functions"]])
    if st.button("Explain"):
        with st.spinner("The local AI is reading the code..."):
            s = call("POST", "/summarize", json={"file": file, "function": None if target == "The whole file" else target})
        if s:
            st.markdown(s["summary"])
            c1, c2 = st.columns(2)
            c1.caption("Header files it includes")
            c1.write(", ".join(s["includes"]) or "none")
            c2.caption("Functions it calls")
            c2.write(", ".join(s["calls"]) or "none")


def compiler_workspace(file: str, items: list[dict]):
    editor_key = f"compiler_source::{file}"
    result_key = f"compiler_result::{file}"
    if editor_key not in st.session_state:
        st.session_state[editor_key] = "\n".join(source_lines(file)) + "\n"

    st.divider()
    title_col, close_col = st.columns([5, 1], vertical_alignment="center")
    title_col.subheader(f"Compiler workspace · {file}")
    if close_col.button("Close", key=f"compiler_close::{file}"):
        st.session_state.pop("compiler_file", None)
        st.rerun()
    st.caption("Edit the complete file. The database is updated only after the focused finding clears, the project builds, and its unit tests pass. Each save keeps up to three previous versions.")

    findings_by_id = {f["id"]: f for f in items}
    selected_id = st.selectbox(
        "Issue to focus",
        list(findings_by_id),
        format_func=lambda fid: f"Line {findings_by_id[fid]['line']} · "
                                f"{CATEGORY_LABEL.get(findings_by_id[fid]['category'], findings_by_id[fid]['category'])} · "
                                f"{findings_by_id[fid]['function'] or 'finding'}",
        key=f"compiler_focus::{file}",
        help="Choose a finding to show its original source location and message.",
    )
    selected = findings_by_id[selected_id]
    lines = st.session_state[editor_key].splitlines()
    if selected:
        st.markdown(f"**{CATEGORY_LABEL.get(selected['category'], selected['category'])} · "
                    f"{file}:{selected['line']}**")
        st.write(selected["message"] or selected["evidence"])
        line = selected["line"]
        if 1 <= line <= len(lines):
            lo, hi = max(1, line - 4), min(len(lines), line + 4)
            snippet = "\n".join(f"{'>' if n == line else ' '} {n:>4}  {lines[n - 1]}"
                                 for n in range(lo, hi + 1))
            st.code(snippet, language="c")
        else:
            st.info("The original finding line is outside the current edited file. Check the message and source below.")

    with st.container(key=f"compiler-editor-{Path(file).stem}"):
        st.text_area("Edit source", key=editor_key, height=420,
                     help="This is a working copy. Use the highlighted finding above as a guide.")
    source = st.session_state[editor_key]
    confirm_ai = False
    if selected["source"] == "llm":
        confirm_ai = st.checkbox("I reviewed this AI-only finding and confirm it is corrected",
                                 key=f"compiler_confirm_ai::{file}::{selected_id}")
    run_col, export_col = st.columns([1.5, 1], vertical_alignment="center")
    if run_col.button("Verify, run tests & save file", key=f"compiler_run::{file}", type="primary",
                      disabled=st.session_state.get("role") != "reviewer",
                      help="Builds and tests a temporary copy, re-scans this finding, then saves the complete file and a recovery version if all checks pass."):
        with st.spinner("Building, re-scanning and testing the edited file..."):
            result = call("POST", "/compiler/run", json={"file": file, "source": source,
                                                            "finding_id": selected_id, "confirm_ai": confirm_ai})
        if result is not None:
            st.session_state[result_key] = {**result, "checked_source": source}
            if result.get("saved"):
                st.session_state.pop("src_cache", None)
                st.session_state["flash"] = f"Verified and saved the complete {file}. Previous versions are available below."
    export_col.download_button("Download edited file", data=source, file_name=file, mime="text/plain",
                               key=f"compiler_download::{file}",
                               help="Downloads this edited working copy using the source file's original name.")
    if st.session_state.get("role") != "reviewer":
        st.caption("A reviewer account is required to run compiler and test checks.")

    result = st.session_state.get(result_key)
    if result:
        if result.get("checked_source") != source:
            st.warning("The source changed after the last check. Run the build and tests again to verify these edits.")
        else:
            status_cols = st.columns(2)
            (status_cols[0].success if result["compiled"] else status_cols[0].error)(
                "Build passed" if result["compiled"] else "Build failed")
            if result["tests_run"]:
                (status_cols[1].success if result["tests_passed"] else status_cols[1].error)(
                    "C unit tests passed" if result["tests_passed"] else "C unit tests failed")
            else:
                status_cols[1].info("Tests skipped because the build failed")
            if result.get("scan_verifiable"):
                (st.success if result.get("scan_clean") else st.error)(
                    "Focused finding cleared on re-scan" if result.get("scan_clean") else
                    "Focused finding is still present or could not be re-scanned")
            elif result.get("confirmation_required"):
                st.warning("Review the AI-only finding and confirm it is corrected before saving.")
            elif result.get("scan_verifiable") is False:
                st.info("Static analysis cannot verify AI-only findings; reviewer confirmation is required.")
            if result.get("saved"):
                st.success("Complete file saved to the project database; this finding is marked fixed.")
        with st.expander("Build and test output"):
            st.code(result["log"][-12000:], language="text")

    versions = call("GET", "/compiler/versions", quiet=True, params={"file": file}) or []
    st.markdown("#### Previous versions")
    if not versions:
        st.caption("No saved versions yet. A copy of the original file is stored after the first verified save.")
    for version in versions:
        version_col, restore_col = st.columns([5, 1.5], vertical_alignment="center")
        version_col.caption(f"{version['saved_at']} · saved by {version['saved_by']}")
        if restore_col.button("Restore", key=f"compiler_restore::{file}::{version['id']}"):
            restored = call("POST", "/compiler/restore", json={"file": file, "version_id": version["id"]})
            if restored:
                st.session_state.pop("src_cache", None)
                st.session_state[f"compiler_requested_source::{file}"] = True
                st.session_state.pop(result_key, None)
                st.session_state["flash"] = f"Restored {file} from its saved version. The version it replaced is now in history."
                st.rerun()


def page_findings():
    header("Findings", "Every problem found so far. Accept real problems, reject false alarms, and check fixes. "
           "The lamp on each finding shows its status: amber open, blue accepted, grey rejected, green fixed.")
    notice()
    if "flash" in st.session_state:
        st.toast(st.session_state.pop("flash"), icon=":material/check_circle:")
    files = ["All files"] + (call("GET", "/files", quiet=True) or [])
    if st.session_state.get("findings_file") not in files:
        st.session_state["findings_file"] = "All files"
    c1, c2 = st.columns([2, 1])
    file = c2.selectbox("File", files, key="findings_file")
    everything = call("GET", "/findings", params={} if file == "All files" else {"file": file}) or []
    # Seed the widget value before rendering any finding controls or the issue selector.
    for fname in {f["file"] for f in everything}:
        requested_focus = st.session_state.pop(f"compiler_requested_focus::{fname}", None)
        if requested_focus is not None and any(f["id"] == requested_focus and f["file"] == fname for f in everything):
            st.session_state[f"compiler_focus::{fname}"] = requested_focus
        if st.session_state.pop(f"compiler_requested_source::{fname}", False):
            st.session_state[f"compiler_source::{fname}"] = "\n".join(source_lines(fname)) + "\n"
    count = {s_: sum(f["status"] == s_ for f in everything) for s_ in ("open", "accepted", "rejected", "fixed")}
    labels = {"All": len(everything), "Open": count["open"], "Accepted": count["accepted"],
              "Rejected": count["rejected"], "Fixed": count["fixed"]}
    status = c1.segmented_control("Show", list(labels), default="Open", format_func=lambda k: f"{k} {labels[k]}",
                                  help="Filter by where each finding is in the review workflow.")
    rows = [f for f in everything if status in (None, "All") or f["status"] == status.lower()]
    if not rows:
        st.info("Nothing here. Go to **Review a file** to run a review, or pick another filter above.")
        return
    order = {"High": 0, "Medium": 1, "Low": 2}
    by_file: dict[str, list] = {}
    for f in sorted(rows, key=lambda f: (f["file"], order.get(f["confidence"], 3), f["line"])):
        by_file.setdefault(f["file"], []).append(f)
    st.caption(f"{len(rows)} findings in {len(by_file)} files · expand a file, then open a finding in the compiler")
    active_file = st.session_state.get("compiler_file")
    for fname, items in by_file.items():
        active_items = [f for f in everything if f["file"] == fname]
        focus_id = st.session_state.get(f"compiler_focus::{fname}")
        workspace_shown = False
        with st.expander(f"{fname} · {len(items)} issues", expanded=(active_file == fname)):
            for f in items:
                render_finding(f)
                if active_file == fname and f["id"] == focus_id:
                    compiler_workspace(fname, active_items)
                    workspace_shown = True
            if active_file == fname and not workspace_shown:
                compiler_workspace(fname, active_items)
    if active_file and active_file not in by_file:
        compiler_items = [f for f in everything if f["file"] == active_file]
        if compiler_items:
            compiler_workspace(active_file, compiler_items)


def page_logs():
    header("Explain a build log", "Paste compiler output and get each warning explained in plain language, linked to "
           "the code it refers to.")
    notice()
    if st.button("Load the sample build log"):
        st.session_state["log_text"] = (ROOT / "data" / "logs" / "build.log").read_text()
    up = st.file_uploader("...or upload a log file", type=["log", "txt"])
    if up and st.session_state.get("log_file_id") != up.file_id:  # load once, then keep the user's edits
        st.session_state["log_file_id"] = up.file_id
        st.session_state["log_text"] = up.getvalue().decode(errors="replace")
    text = st.text_area("Build log", key="log_text", height=200,
                        placeholder="sensor_adc.c:24:9: warning: variable 'sum' is uninitialized ...")
    if st.button("Explain warnings", type="primary", disabled=not text.strip()):
        with st.spinner("Matching warnings to the code and asking the local AI..."):
            res = call("POST", "/logs/analyze", json={"text": text})
        if res == []:
            st.info("No compiler warnings or errors were found in that text.")
        for e in res or []:
            with st.container(border=True):
                st.markdown(f"**{e['severity'].capitalize()}** in `{e['file']}:{e['line']}`: {e['message']}"
                            + (f"  (compiler flag `{e['flag']}`)" if e["flag"] else ""))
                st.write(e["explanation"] or "No explanation available (the code is not accessible to your account).")
                if e["citation"]:
                    st.caption(f"Source: {e['citation']}")


def page_report():
    header("Report", "What this review produced: problems found, decisions made and fixes verified. Export the "
           "accepted and verified findings for the team's workflow system.")
    rows = call("GET", "/findings") or []
    decided = [r for r in rows if r["status"] != "open"]
    fixed = [r for r in rows if r["status"] == "fixed"]
    done = [r for r in rows if r["status"] in ("accepted", "fixed")]
    stages = [("Found", len(rows), "problems reported by the tools and the AI"),
              ("Decided", len(decided), "accepted or rejected by a reviewer"),
              ("Verified", len(fixed), "fixes that built, re-scanned and passed the tests")]
    st.html('<div class="journey">' + "".join(
        f'<div class="stage frost"><b>{n}</b><span>{html.escape(name)}</span><small>{html.escape(why)}</small></div>'
        for name, n, why in stages) + "</div>")
    still_open = len(rows) - len(decided)
    if still_open:
        st.page_link(PAGE["findings"], label=f"{still_open} findings still need a decision", icon=":material/arrow_forward:")
    if not done:
        st.info("Nothing to export yet. Accept findings on the **Findings** page first.")
        return
    st.markdown(f"## In the export ({len(done)})")
    st.dataframe([{"Status": r["status"].capitalize(), "Where": f"{r['file']}:{r['line']}",
                   "Problem": r["category"].replace("-", " "), "Rule": r["rule"] or "-",
                   "Confidence": r["confidence"]} for r in done], hide_index=True, use_container_width=True)
    if st.button("Export report", type="primary", icon=":material/ios_share:"):
        res = call("POST", "/export")
        if res:
            st.session_state["last_export"] = res
    res = st.session_state.get("last_export")
    if res:
        st.success(f"Exported {res['count']} findings to {Path(res['markdown']).parent}")
        dl = st.container(horizontal=True, gap="small")
        dl.download_button("Download report (Markdown)", Path(res["markdown"]).read_text(),
                           file_name=Path(res["markdown"]).name, icon=":material/description:")
        dl.download_button("Download data (JSON)", Path(res["json"]).read_text(), file_name=Path(res["json"]).name,
                           icon=":material/data_object:")


def page_glossary():
    if "token" not in st.session_state:
        st.page_link(PAGE[""], label="Back to sign in", icon=":material/arrow_back:")
    header("Glossary", "What every term in this project means, in plain English.")
    q = st.text_input("Search terms", placeholder="e.g. RAG, null pointer, precision").strip().lower()
    shown = 0
    for group, terms in GLOSSARY.items():
        hits = {t: d for t, d in terms.items() if q in t.lower() or q in d.lower()}
        if not hits:
            continue
        shown += len(hits)
        st.markdown("## " + group)
        st.html('<dl class="gloss">' + "".join(f"<dt>{html.escape(t)}</dt><dd>{html.escape(d)}</dd>"
                                               for t, d in hits.items()) + "</dl>")
    if not shown:
        st.info(f"No term matches '{q}'. Try a shorter word.")


def page_activity():
    header("Activity log", "Every sign-in, review, decision and export, newest first. Reviewers only.")
    rows = call("GET", "/audit") or []
    st.dataframe(rows, use_container_width=True, hide_index=True,
                 column_order=["ts", "username", "action", "detail"],
                 column_config={"ts": "Time (UTC)", "username": "User", "action": "Action", "detail": "Details"})


# ---------- sign-in and navigation ----------
restore_session()
action = st.session_state.pop("cookie_action", None)
if action == "clear":
    _write_cookie("", 0)
elif action == "set":
    _write_cookie(st.session_state["token"], SESSION_SECONDS)

if "token" in st.session_state:
    with st.sidebar:
        st.markdown(f"Signed in as **{st.session_state['username']}** ({st.session_state['role']})")
        if st.button("Sign out", icon=":material/logout:", help="End your session on this browser."):
            call("POST", "/logout", quiet=True)
            end_session("Signed out.")
            st.rerun()


def signed_in(page, reviewer_only: bool = False):
    """Every page stays reachable by its link; protected ones explain what is needed instead of vanishing."""
    def run():
        if "token" not in st.session_state:
            page_signin()
        elif reviewer_only and st.session_state.get("role") != "reviewer":
            header(page.__doc__ or "Reviewers only", "This page is available to reviewer accounts only.")
        else:
            page()
    run.__name__ = page.__name__
    return run


page_review.__doc__, page_findings.__doc__, page_ask.__doc__ = "Review a file", "Findings", "Ask about the code"
page_logs.__doc__, page_report.__doc__, page_activity.__doc__ = "Explain a build log", "Report", "Activity log"
page_start.__doc__ = "Start here"
pages = [st.Page(signed_in(page_start), title="Start here", icon=":material/home:", default=True),
         st.Page(signed_in(page_review), title="Review a file", icon=":material/search_check:", url_path="review"),
         st.Page(signed_in(page_findings), title="Findings", icon=":material/fact_check:", url_path="findings"),
         st.Page(signed_in(page_ask), title="Ask about the code", icon=":material/forum:", url_path="ask"),
         st.Page(signed_in(page_logs), title="Explain a build log", icon=":material/terminal:", url_path="logs"),
         st.Page(signed_in(page_report), title="Report", icon=":material/description:", url_path="report")]
pages.append(st.Page(signed_in(page_activity, reviewer_only=True), title="Activity log",
                     icon=":material/history:", url_path="activity"))
pages.append(st.Page(page_glossary, title="Glossary", icon=":material/menu_book:", url_path="glossary"))
PAGE = {pg.url_path: pg for pg in pages}
st.navigation(pages, position="sidebar" if "token" in st.session_state else "hidden").run()
