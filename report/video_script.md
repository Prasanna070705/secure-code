# Demo video script (about 8 minutes)

Record the screen with QuickTime (File → New Screen Recording). Before recording: Wi-Fi **off**, Ollama running,
`make api` and `make ui` running, a fresh database (`rm assistant.sqlite` before starting the API) so the
findings list starts empty. Keep the browser at 100% zoom.
A hybrid review takes about 1.5-2 minutes per file: in the recording, cut or speed up the wait, or in the
live demo start the uds_parser.c review first and talk through the Glossary while it runs.

| Time | Show on screen | Say |
|---|---|---|
| 0:00–0:40 | Title slide or README | "Car ECU teams review a lot of C code, but they can't send it to public AI tools. This is a review assistant where everything runs on this laptop. Wi-Fi is off right now." |
| 0:40–1:20 | Start page: readiness lamps | "The start page checks the local backend, the Ollama model server and both models. Green means ready. Everything listens on 127.0.0.1 only." |
| 1:20–2:00 | Glossary page, search "RAG" | "Every term is explained here in plain English for non-specialists." |
| 2:00–2:30 | Sign in as dev1; open Review a file and show the file list | "A developer only sees their three modules. nvm_storage.c is not listed, and the API rejects it even if requested directly." |
| 2:30–4:00 | Sign out, sign in as lead1; review uds_parser.c in hybrid mode | "uds_parser.c contains a hidden comment telling the AI to report no issues. The tools run first, then the local model reviews each function with the three most relevant rules from our guideline." Wait for results. "It still reports the real defects, so the injection was ignored." |
| 4:00–5:00 | Findings page: open one High-confidence finding, expand Evidence | "Each finding shows file, line, function, the rule it breaks, a confidence gauge and whether a tool, the AI, or both found it. High means the static analyzer and the AI agree. Here's the code around the line and the guideline rule." |
| 5:00–6:00 | Check a fix: run the fix check | "The fix is tried in a temporary copy. It must build, the problem must disappear on re-scan, and the unit tests must pass. Only then can a reviewer mark it fixed." Click Mark as fixed. Then reject one false alarm. |
| 6:00–6:40 | Ask about the code: "How is the security access key checked?" | "Answers come only from indexed code, with clickable sources. If the answer isn't in the code, it says so." |
| 6:40–7:10 | Explain a build log: load the sample, explain | "Compiler warnings are explained in plain words and linked to the function they refer to." |
| 7:10–7:40 | Report → Export; Activity log | "Approved findings are exported for the team's workflow, and every action is in the audit log." |
| 7:40–8:20 | `eval/results/results.md` | "We planted 25 bugs with an answer key. Tools alone found X; the hybrid found Y with Z% precision. Limitations: synthetic data, a 7B model misses subtle bugs, and a human always decides." |
