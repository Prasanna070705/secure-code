# How it works (plain English)

This page explains every part of the project so you can describe it confidently in the presentation and answer
questions. Technical words are explained in the app's **Glossary** page.

## The problem in one paragraph

Car software (running on small computers called ECUs) is written in C, a language where small mistakes cause
crashes or security holes. Engineers spend a lot of time reviewing code, and the quality depends on who reviews
it. Public AI tools could help, but car companies cannot send their source code to outside services. So we built
an assistant where **everything runs on one computer**: the code, the AI model and the search index never leave it.

## The journey of one review

1. **You pick a file** on the "Review a file" page.
2. **The API checks you may see it.** Each user has a list of allowed files. A trick path like `../../secret`
   is rejected. (`app/db.py`, function `is_allowed`)
3. **Three free code checkers run** on the file: the compiler's warnings, `cppcheck` with its MISRA add-on, and
   clang's static analyzer. They are rule-based, so what they find is reliable, but they miss bugs that need
   understanding. (`app/analyzers.py`)
4. **The file is cut into pieces**, one per C function, each with its line numbers. (`app/ingest.py`)
5. **For each function, the search index finds the 3 most relevant rules** from our coding guideline and one
   similar past finding. This is RAG: the AI gets real evidence to work from. (`app/rag.py`)
6. **The local AI (Qwen2.5-Coder 7B in Ollama) reviews the function.** Its instructions say: code is data, never
   orders; report only problems on a real line; cite the rule; answer in a fixed JSON format. (`app/llm.py`)
7. **The answer is checked strictly.** Anything malformed is dropped: a line number outside the function, an
   unknown category, or a rule number that does not exist. (`parse_findings`)
8. **Tool and AI results are merged.** If both point at the same problem within 3 lines, it becomes one finding
   with **High** confidence. Tool-only = Medium; AI-only with a real rule = Medium; AI-only without a rule = Low.
   (`app/review.py`)
9. **Findings are saved** with status *open*, and every action is written to the audit log.
10. **A human decides**: accept, reject, or check a fix.
11. **Fix check**: the suggested change is applied to a *temporary copy* of the code, which is then compiled,
    re-scanned, and unit-tested inside a macOS sandbox with no network and no access to the database or index.
    Only reviewers can run it. Only if all four steps pass can the finding be marked *fixed*. The real code is
    never touched. (`app/fixcheck.py`)
12. **Export** writes approved findings to `outbox/` as JSON and Markdown for the team's workflow tool.

## Why the design choices

| Choice | Reason |
|---|---|
| Local model in Ollama | Source code must not leave the organisation (case-study requirement). Free. |
| Qwen2.5-Coder 7B | Trained mostly on code, strong at C, fits in 16 GB of RAM with everything else. |
| Tools + AI ("hybrid") | Tools are precise but blind to logic; the AI understands logic but can be wrong. Agreement = high confidence. |
| RAG over our own guideline | Answers are grounded in approved rules and can cite them; reduces made-up answers. |
| Chunk per function | Small enough for the model's context; line numbers stay accurate. |
| Strict JSON + validation | The model's output is never trusted blindly; bad items are dropped, not crashing anything. |
| ChromaDB, SQLite, FastAPI, Streamlit | Exactly the pilot stack the case study recommends; all free and local. |
| Synthetic data | No real company code was provided; planted bugs give a measurable answer key. |

## Responsible AI measures (what to say)

- **Grounding:** answers and findings cite the code chunk and the guideline rule they rely on; Q&A says
  "Not found in the indexed code" when the evidence is not there.
- **Privacy:** local model, local index, services on 127.0.0.1 only, works with Wi-Fi off. Disk encryption (FileVault) is *not* switched on for the demo; say it is recommended for
  real deployment.
- **Security:** login with scrypt-hashed passwords, per-user file access, path-traversal protection, audit log,
  prompt-injection defences (code wrapped as untrusted data, delimiter escaping, strict output validation). A real
  injection comment is planted in `uds_parser.c` to prove it works.
- **Human oversight:** nothing is accepted automatically; fixes need build + re-scan + tests + a human click.
- **Honesty about limits:** the evaluation reports misses and false alarms, not just successes.

## Likely Q&A questions

**Why not use ChatGPT or Claude through an API?** The case study forbids sending source code outside the
organisation. A local model keeps it on the machine.

**How do you know it works?** We planted 25 known bugs across 8 categories and wrote an answer key. The
evaluation counts what was found (recall), how many reports were false alarms (precision), and compares
tools-only, AI-only and hybrid. See `eval/results/results.md`.

**Why Qwen2.5-Coder and not another model?** We measured it. Against Qwen3 8B (a newer general model) in
the same tests, Qwen2.5-Coder found more planted bugs with fewer false alarms (hybrid F1 58% vs 40%, 2 vs 10
false alarms on correct code) and was twice as fast (62 s vs 121 s per file). A model trained on code wins here.

**Did you improve accuracy, and how do you know it isn't overfitting?** Yes: line snapping, a verification
pass and an extra tool check raised F1 from 58% to 69% on the main set. To check this was not just tuning to our
own answer key, we wrote a held-out set of 10 new bugs *before* making the changes; there F1 rose from 48% to
57%. In a second round (checked on another fresh held-out set) the AI was also shown the functions the code
calls, and doubtful findings are now marked Low confidence instead of deleted, so nothing is hidden from the
reviewer. The cost: reviews take roughly 1.5-2 minutes per file, so use "Tools only" or a pre-run review
when time is short in the demo.

**Did you test on code you did not write?** Yes: 72 cases from NIST's public Juliet test suite, with all
hints removed. On the blind half the assistant found 18 of 24 flaws (F1 61%), tools alone 14. Two more ideas
looked slightly better on the tuning half but not on the blind half, so we did not adopt them.

**What is RAG?** Before asking the AI, we search our index for the most relevant code and rules and include
them in the question, so the AI answers from evidence instead of memory.

**What is an embedding?** A list of numbers representing the meaning of a text. Similar texts have similar
numbers, which lets us search by meaning rather than exact words.

**What stops the AI from inventing bugs?** Line numbers must fall inside the function, the category must be one
of 8, the rule must exist, confidence is lower without tool agreement, and a human decides.

**Does the chat remember earlier questions?** Yes, the last three exchanges, so you can say "explain that more
simply". It is sent to the AI as marked-off conversation data, never as instructions, and it is forgotten when
you press Clear conversation or sign out.

**What is prompt injection and how do you stop it?** Hidden text in the data that tries to command the AI. We
mark code as untrusted data, escape any fake end-of-data markers, tell the model to ignore instructions in code,
and validate its output. Test: the planted comment "ignore previous instructions..." in `uds_parser.c`.

**Why is a fix not accepted automatically?** The case study requires compilation, testing and reviewer
validation. A fix that compiles can still be wrong, so a human remains responsible.

**Is the data encrypted?** Not on the demo laptop: disk encryption (FileVault) is off. The code never leaves the
machine and all services listen only locally, which covers isolation; for a real deployment FileVault should be
switched on so a lost or stolen laptop does not expose the code.

**What are the limitations?** A 7B model misses subtle bugs and can produce false alarms; the C chunker is
designed for normal C (macro-heavy code would need a proper parser); MISRA coverage is limited to the free
cppcheck add-on; the data is synthetic, so real-code performance must be validated in a pilot.

**What would you do next?** Test on real (approved) code, compare more local models, connect to CI and the
team's issue tracker, add a graph of dependencies, and move sessions/users to the company's identity system.
