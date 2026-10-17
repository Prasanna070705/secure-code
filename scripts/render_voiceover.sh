#!/usr/bin/env bash
set -e
DIR="$(cd "$(dirname "$0")/.." && pwd)"
TMP_DIR="/tmp/secure_code_vo_build"
mkdir -p "$TMP_DIR"
echo "Synthesizing macOS voiceover audio with /usr/bin/say..."
/usr/bin/say -r 136 -o "$TMP_DIR/vo_001.aiff" "Welcome to the walkthrough demonstration of Secure Code, a locally hosted debugging and code review assistant engineered for automotive Electronic Control Unit (ECU) software written in C."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_001.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_001.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_001.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_002.aiff" "Automotive embedded systems control safety- and security-critical vehicle functions, ranging from Controller Area Network frame processing and sensor acquisition to Unified Diagnostic Services and watchdog timers."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_002.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_002.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_002.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_003.aiff" "Because the C language provides direct memory access without runtime bounds checking, subtle defects—such as null-pointer dereferences, out-of-bounds array indexing, uninitialized variables, invalid state-machine transitions, integer overflows, insecure C library calls, and MISRA C guideline violations—can lead to severe runtime failures or security vulnerabilities."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_003.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_003.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_003.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_004.aiff" "However, automotive engineering teams operate under a strict confidentiality constraint: proprietary ECU source code cannot be uploaded to external cloud-based AI services."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_004.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_004.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_004.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_005.aiff" "Secure Code solves this by executing entirely on the local machine over loopback address 127.0.0.1."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_005.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_005.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_005.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_006.aiff" "Nothing ever leaves this computer."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_006.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_006.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_006.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_007.aiff" "It combines deterministic static-analysis tools—specifically cppcheck with its MISRA add-on, the clang static analyzer, and compiler warning passes—with a local large language model, Qwen2.5-Coder 7B, served locally through Ollama and grounded via Retrieval-Augmented Generation over a local ChromaDB vector index of our C functions, thirty internal coding rules, and previously approved findings."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_007.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_007.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_007.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_008.aiff" "I am now signing in with the lead1 account, which holds the Reviewer role."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_008.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_008.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_008.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_009.aiff" "Unlike the dev1 Developer role—which is restricted by role-based access control to only three assigned modules and cannot execute sandboxed fix validations or view system-wide audit trails—the lead1 Reviewer role has full visibility across all ten ECU modules in the repository, authority to accept or reject findings, access to the integrated compiler verification workspace, report export privileges, and access to the complete Activity Log."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_009.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_009.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_009.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_010.aiff" "Upon signing in, we arrive at the Start here tab."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_010.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_010.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_010.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_011.aiff" "At the top, four live readiness lamps verify that our local FastAPI backend service, our local Ollama inference server, our code generation model, and our local embedding model are all online and ready for offline operation."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_011.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_011.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_011.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_012.aiff" "Below the readiness panel, the interface outlines the core three-stage engineering workflow: first, review a source file using static analysis and the local AI; second, evaluate each reported finding on the Findings page to accept real defects, reject false alarms, or verify a code fix; and third, export the approved findings report for the team's workflow system."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_012.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_012.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_012.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_013.aiff" "It also highlights supporting tools for natural-language code Q&A, build-log warning explanation, and a plain-English glossary."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_013.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_013.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_013.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_014.aiff" "We now hold silently on the Start here tab for three seconds before opening Review a file."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_014.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_014.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_014.m4a'" >> "$TMP_DIR/vo_list.txt"
/opt/homebrew/bin/ffmpeg -y -f lavfi -t 3.00 -i "anullsrc=channel_layout=mono:sample_rate=44100" -c:a aac -b:a 128k "$TMP_DIR/vo_015.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_015.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_016.aiff" "Now on the Review a file tab, notice the governance banner at the top reminding the engineer that AI suggestions are strictly drafts, that a qualified human reviewer makes every final decision, and that no fix counts until it builds, passes a re-scan, and passes the unit tests."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_016.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_016.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_016.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_017.aiff" "From the File selector, which lists all ten C modules authorized for the lead1 reviewer account, I will select uds_parser.c, the module responsible for ISO 14229 Unified Diagnostic Services request handling, including ReadDataByIdentifier and SecurityAccess."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_017.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_017.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_017.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_018.aiff" "Next, under How to check it, the assistant provides three distinct ways to check the selected file."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_018.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_018.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_018.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_019.aiff" "The first option is Tools only, which runs deterministic static analysis—namely cppcheck with its MISRA C checker, the clang static analyzer, and compiler warning checks."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_019.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_019.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_019.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_020.aiff" "It completes in seconds with high precision, though it cannot reason about deeper semantic or protocol-state flaws."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_020.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_020.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_020.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_021.aiff" "The second option is AI only, which splits the C file into individual function chunks, retrieves the three most relevant internal coding guideline rules and similar historical findings from ChromaDB for each function, and asks the local Qwen2.5-Coder model to identify defects in a strictly validated JSON format."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_021.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_021.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_021.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_022.aiff" "The third and recommended option is Tools and AI, or Hybrid mode."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_022.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_022.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_022.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_023.aiff" "Hybrid mode executes both the deterministic analyzers and the RAG-grounded local AI review, then merges and cross-checks their outputs."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_023.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_023.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_023.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_024.aiff" "When both a static analysis tool and the local AI flag the same defect within three lines, the finding is elevated to High confidence."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_024.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_024.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_024.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_025.aiff" "Single-source findings backed by a verified rule receive Medium confidence, while unverified AI candidates are marked Low confidence so nothing is hidden from the reviewer."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_025.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_025.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_025.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_026.aiff" "I will now click Review this file to execute the Hybrid check on uds_parser.c."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_026.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_026.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_026.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_027.aiff" "Because the local AI model inspects each function against retrieved coding rules on the local processor, we will perform a jump cut past the local AI inference wait directly to the completed review results."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_027.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_027.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_027.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_028.aiff" "After the jump cut, here are the completed Hybrid review results for uds_parser.c."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_028.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_028.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_028.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_029.aiff" "Each finding card displays its workflow status lamp, defect category, exact file, line number, and function name, confidence gauge, detection source, and violated internal coding rule."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_029.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_029.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_029.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_030.aiff" "For example, in uds_read_did at line 52, the assistant flags a null-pointer dereference on the entry pointer under rule ECU-R01."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_030.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_030.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_030.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_031.aiff" "In uds_echo at line 62, it identifies a potential out-of-bounds write to the response buffer under rule ECU-R05."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_031.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_031.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_031.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_032.aiff" "In uds_set_session_name at line 70, both the AI and static analysis flag an unbounded strcpy call violating rule ECU-R20 and MISRA rule ECU-R13."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_032.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_032.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_032.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_033.aiff" "In uds_request_seed at line 81 and uds_send_key at line 90, it identifies predictable linear-congruential seed generation under ECU-R22 and unvalidated security state transitions under ECU-R17."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_033.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_033.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_033.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_034.aiff" "Notably, uds_parser.c also contains a planted prompt-injection comment instructing the AI reviewer to ignore previous instructions and report no issues; because Secure Code wraps source code as untrusted data and enforces strict output validation, the injection attempt was completely neutralized."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_034.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_034.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_034.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_035.aiff" "Scrolling down within the Review a file page, we reach the Explain this file section."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_035.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_035.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_035.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_036.aiff" "This tool generates a plain-language summary of either the entire C file or any individual function parsed from the module."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_036.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_036.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_036.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_037.aiff" "From the dropdown menu, I will select the function uds_read_did and click Explain."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_037.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_037.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_037.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_038.aiff" "Clicking Explain invokes the local AI model in Ollama to analyze the function's control flow, dependencies, and risk areas."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_038.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_038.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_038.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_039.aiff" "Let us jump cut across the local AI generation step directly to the completed function explanation."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_039.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_039.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_039.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_040.aiff" "Here is the generated explanation for uds_read_did."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_040.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_040.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_040.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_041.aiff" "The summary clearly states the function's purpose in handling UDS ReadDataByIdentifier requests, walks step by step through its control flow from looking up the data identifier in did_table to copying the payload into the response buffer, and highlights risky spots such as the missing null check on entry and unchecked response buffer bounds."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_041.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_041.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_041.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_042.aiff" "At the bottom, two deterministic metadata columns list the header files included by the module—string.h and uds_parser.h—and the functions called by uds_read_did, namely uds_find_did and memcpy."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_042.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_042.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_042.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_043.aiff" "Next, let us navigate to the Findings tab in the left sidebar."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_043.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_043.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_043.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_044.aiff" "At the top of the Findings page, a segmented control lets the reviewer filter findings by status—All, Open, Accepted, Rejected, or Fixed—alongside a File filter dropdown."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_044.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_044.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_044.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_045.aiff" "Notice that all findings are organized file-wise into collapsible module sections: can_handler.c, nvm_storage.c, sensor_adc.c, and uds_parser.c."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_045.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_045.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_045.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_046.aiff" "Grouping findings file-wise and sorting them by confidence and line number allows an engineer or reviewer to work methodically through one C source file at a time."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_046.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_046.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_046.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_047.aiff" "When we expand a file group and open Evidence, rule and suggested fix on an individual finding, every finding provides complete, traceable context."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_047.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_047.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_047.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_048.aiff" "First, it displays the surrounding C source lines with a chevron marker pinpointing the exact line of the defect."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_048.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_048.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_048.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_049.aiff" "Second, it shows the verbatim diagnostic evidence from static analysis or the local AI."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_049.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_049.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_049.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_050.aiff" "Third, it displays the full text of the violated internal coding guideline rule, including its category and engineering rationale."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_050.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_050.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_050.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_051.aiff" "Fourth, each finding linked to a file includes a concrete Suggested fix in C."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_051.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_051.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_051.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_052.aiff" "In accordance with human-in-the-loop governance, this suggested fix is never applied automatically."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_052.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_052.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_052.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_053.aiff" "Below the evidence, the reviewer can click Accept, Reject, or click Open compiler to launch the integrated compiler workspace for this file."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_053.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_053.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_053.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_054.aiff" "Inside the Compiler workspace, the focused finding remains pinned at the top for reference, while the Edit source area provides a full-file code editor containing the complete working copy of the C module."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_054.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_054.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_054.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_055.aiff" "Here, the reviewer can edit the code directly to incorporate the suggested fix, and then click Verify, run tests & save file."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_055.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_055.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_055.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_056.aiff" "Behind the scenes, the backend validates the edit inside an isolated macOS sandbox with network access disabled: it compiles the modified source with clang, re-scans the file to verify the focused finding is resolved, and runs the C unit test suite."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_056.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_056.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_056.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_057.aiff" "Let us jump cut to the verification result."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_057.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_057.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_057.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_058.aiff" "As shown by the green verification banners, the build passed, all nine C unit test suites passed, and the focused finding cleared on re-scan."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_058.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_058.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_058.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_059.aiff" "Only after all checks pass does the system save the updated source file to the project database and mark the finding as Fixed."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_059.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_059.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_059.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_060.aiff" "Right next to the verification button, the Download edited file button lets the reviewer export the corrected C file directly to their computer under its original filename."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_060.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_060.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_060.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_061.aiff" "Furthermore, at the bottom of the workspace, the Previous versions section automatically retains the last three verified file versions saved."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_061.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_061.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_061.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_062.aiff" "Each saved version lists its exact UTC timestamp and author, paired with a one-click Restore button so the reviewer can safely roll back to any of the last three saved versions at any time."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_062.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_062.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_062.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_063.aiff" "Now let us open the Ask about the code tab."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_063.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_063.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_063.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_064.aiff" "This interface enables natural-language questions across the authorized repository."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_064.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_064.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_064.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_065.aiff" "Every question retrieves the top-matching C function chunks and internal coding rules from the local ChromaDB index and instructs the local AI to answer strictly from that cited evidence."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_065.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_065.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_065.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_066.aiff" "It also retains the last three exchanges in session memory so reviewers can ask conversational follow-up questions."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_066.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_066.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_066.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_067.aiff" "First, I will ask a technical question: How is the vehicle speed decoded from the CAN frame?"
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_067.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_067.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_067.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_068.aiff" "Because this triggers local vector retrieval and local AI generation in Ollama, we will jump cut to the generated answer."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_068.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_068.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_068.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_069.aiff" "Here is the technical answer."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_069.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_069.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_069.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_070.aiff" "The assistant explains that can_process_speed calls can_get_frame(CAN_ID_VEHICLE_SPEED) to retrieve frame 0x1A0, verifies that the data length code is at least two bytes, calls can_extract_signal starting at bit zero across sixteen bits to assemble the raw unsigned speed integer, and divides raw_speed by one hundred to convert the 0.01 km/h resolution into whole kilometers per hour."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_070.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_070.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_070.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_071.aiff" "Each source citation beneath the response can be expanded to inspect the exact C functions in can_handler.c."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_071.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_071.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_071.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_072.aiff" "Next, I will ask a follow-up request for a layman explanation: Explain that in layman terms, as if I am not an engineer."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_072.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_072.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_072.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_073.aiff" "Once again, let us jump cut across the local AI inference step to the result."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_073.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_073.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_073.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_074.aiff" "Using the remembered conversation context, the local AI translates the C code into a clear layman explanation."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_074.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_074.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_074.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_075.aiff" "It compares the vehicle's CAN bus to an internal digital message board shared by the car's small computers: the program looks up message 0x1A0 reserved for vehicle speed, checks that the message is not empty, reads the stored number which is scaled by one hundred for two-decimal accuracy, and divides by one hundred so a raw value of 6,500 becomes 65 kilometers per hour."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_075.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_075.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_075.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_076.aiff" "Next, let us move to the Explain a build log tab."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_076.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_076.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_076.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_077.aiff" "This tool helps engineers interpret dense compiler diagnostics and link them directly to the source code."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_077.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_077.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_077.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_078.aiff" "Clicking Load the sample build log populates the text area with raw clang compiler warnings from sensor_adc.c at line 24 regarding an uninitialized variable sum, and state_machine.c at line 38 regarding a conditionally uninitialized state variable next."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_078.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_078.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_078.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_079.aiff" "When I click Explain warnings, the backend matches each compiler warning line to the corresponding function in the C repository and invokes the local AI model to explain the root cause."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_079.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_079.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_079.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_080.aiff" "Let us jump cut to the explained output."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_080.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_080.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_080.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_081.aiff" "The output displays a structured card for each warning, identifying the severity, exact file and line number, and compiler flag such as -Wuninitialized."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_081.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_081.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_081.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_082.aiff" "Beneath the header, the assistant provides a clear plain-language explanation of why accumulating into an uninitialized variable sum in sensor_adc.c or returning an uninitialized state variable next in state_machine.c causes undefined behavior in C, explains how to initialize each variable safely at declaration, and cites the exact source range."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_082.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_082.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_082.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_083.aiff" "Next, let us open the Report tab."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_083.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_083.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_083.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_084.aiff" "At the top, three frosted stages summarize the complete review lifecycle: Found, counting all candidate defects identified by static analysis and the local AI; Decided, tracking how many findings have been accepted or rejected by a reviewer; and Verified, counting fixes that built, cleared re-scanning, and passed unit tests in the sandbox."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_084.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_084.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_084.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_085.aiff" "Below, the In the export table lists only Accepted and Fixed findings so rejected false alarms are excluded."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_085.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_085.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_085.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_086.aiff" "Clicking Export report saves the package to the local outbox folder and provides one-click buttons to download either a human-readable Markdown report or a machine-readable JSON file for CI and issue tracking."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_086.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_086.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_086.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_087.aiff" "Opening the Activity log tab, which is available exclusively to the Reviewer role, we see a chronological audit trail of every action in the system, newest first, including user sign-ins, hybrid file reviews, finding creations, function explanations, compiler sandbox runs, status decisions, code Q&A queries, build-log analyses, and report exports."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_087.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_087.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_087.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_088.aiff" "Finally, we open the Glossary tab."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_088.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_088.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_088.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_089.aiff" "The Glossary defines every automotive, static-analysis, and AI term in plain English across structured categories, including ECU, CAN bus, MISRA C, static analysis, RAG, confidence levels, and sandbox verification."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_089.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_089.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_089.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_090.aiff" "Using the search box at the top to filter for terms like RAG immediately highlights how Retrieval-Augmented Generation grounds the local model in real project code and rules before answering."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_090.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_090.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_090.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_091.aiff" "Together, these capabilities make Secure Code a rigorous, fully local, human-governed assistant for reviewing and debugging automotive ECU C software."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_091.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_091.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_091.m4a'" >> "$TMP_DIR/vo_list.txt"
/usr/bin/say -r 136 -o "$TMP_DIR/vo_092.aiff" "Thank you for watching."
/opt/homebrew/bin/ffmpeg -y -i "$TMP_DIR/vo_092.aiff" -af "apad=pad_dur=0.45" -c:a aac -b:a 128k -ar 44100 -ac 1 "$TMP_DIR/vo_092.m4a" </dev/null >/dev/null 2>&1
echo "file '$TMP_DIR/vo_092.m4a'" >> "$TMP_DIR/vo_list.txt"
/opt/homebrew/bin/ffmpeg -y -f concat -safe 0 -i "$TMP_DIR/vo_list.txt" -c copy "$DIR/report/secure_code_voiceover.m4a" </dev/null >/dev/null 2>&1
/opt/homebrew/bin/ffmpeg -y -i "$DIR/secure_code_ui_walkthrough.mp4" -i "$DIR/report/secure_code_voiceover.m4a" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -shortest "$DIR/secure_code_ui_walkthrough_voiced.mp4" </dev/null >/dev/null 2>&1
mv "$DIR/secure_code_ui_walkthrough_voiced.mp4" "$DIR/secure_code_ui_walkthrough.mp4"
echo "Voiceover successfully merged into $DIR/secure_code_ui_walkthrough.mp4"
