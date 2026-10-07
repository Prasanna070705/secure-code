"""Plain-English definitions of every term used in the project, grouped by topic."""

GLOSSARY = {
    "Cars and their software": {
        "ECU": "Electronic Control Unit. A small computer inside a car that controls one job, such as the brakes, "
               "the engine fan or the door locks. A modern car has dozens of them.",
        "Embedded software": "Software that runs inside a device (like an ECU) rather than on a PC or phone. "
                             "It usually has very little memory and must never crash.",
        "C (programming language)": "The language most car software is written in. It is fast, but it lets "
                                    "programmers make memory mistakes easily, which is why careful review matters.",
        "CAN bus": "The network that ECUs use to talk to each other inside a car. Messages on it are called frames.",
        "CAN frame": "One message on the CAN bus: an identifier plus up to 8 bytes of data (for example, vehicle speed).",
        "Signal": "One value packed inside a CAN frame, such as speed or temperature.",
        "UDS": "Unified Diagnostic Services (ISO 14229). The language a workshop tester uses to talk to an ECU: "
               "read data, clear fault codes, unlock protected functions.",
        "DID": "Data Identifier. A number that names one piece of diagnostic data, e.g. 0xF190 = the car's VIN.",
        "Security access (seed and key)": "A UDS lock. The ECU sends a random number (seed); the tester must answer "
                                         "with the right key. Only then are protected functions unlocked.",
        "NVM": "Non-Volatile Memory. Storage that keeps its contents when the car is switched off, like a tiny hard disk.",
        "Watchdog": "A safety timer. If the software stops 'kicking' it in time, the watchdog resets the ECU, "
                    "so a frozen program cannot stay frozen.",
        "PWM": "Pulse-Width Modulation. Switching power on and off very fast to control things like motor speed. "
               "The 'duty' is the percentage of time it is on.",
        "ADC": "Analogue-to-Digital Converter. Turns a sensor voltage into a number the software can use.",
        "State machine": "Code that keeps track of which mode the ECU is in (start-up, running, fault...) and "
                         "which moves between modes are allowed.",
        "ISO 26262": "The international standard for functional safety of car electronics: making sure faults "
                     "cannot cause dangerous behaviour.",
        "ISO/SAE 21434": "The international standard for car cybersecurity.",
    },
    "Coding rules and code problems": {
        "MISRA C": "A widely used rulebook for writing safe C in cars. Its text is copyrighted, so this project only "
                   "refers to rule numbers and uses its own wording.",
        "Internal coding guideline": "This project's own rulebook (rules ECU-R01 to ECU-R30). The assistant quotes it "
                                     "when it explains why something is a problem.",
        "Rule ID (ECU-Rnn)": "The number of a rule in the internal guideline, e.g. ECU-R05 = array indices must be "
                             "smaller than the array size.",
        "Defect / bug": "A mistake in the code that can make the program behave wrongly.",
        "Null pointer": "A pointer is an address in memory. 'Null' means it points nowhere. Using it anyway crashes the ECU.",
        "Out-of-bounds access": "Reading or writing past the end of a list (array) in memory. It corrupts other data "
                                "and is a classic security hole.",
        "Buffer overflow": "An out-of-bounds write: putting more data into a memory area than it can hold.",
        "Resource leak": "Taking something (memory, an open file) and never giving it back. Over time the ECU runs out.",
        "Integer overflow": "A number becoming too big for its type and silently wrapping around, e.g. 255 + 1 = 0.",
        "Uninitialised variable": "A variable used before it was given a value, so it contains random leftover data.",
        "Invalid state transition": "The program moving to a mode it should not be allowed to reach, such as running "
                                    "again while a fault is still active.",
        "Insecure API": "A standard function that is known to be dangerous, such as strcpy or sprintf, because it "
                        "does not check sizes.",
        "Compiler": "The tool that turns C source code into a program. It also prints warnings about suspicious code.",
        "Compiler warning": "A message from the compiler saying 'this looks wrong' even though it still built.",
        "Build log": "The text the compiler prints while building, including its warnings and errors.",
        "Static analysis": "Checking code automatically without running it. It is rule-based and repeatable.",
        "cppcheck": "A free static-analysis tool for C. Its MISRA add-on checks many MISRA rules.",
        "Clang static analyzer": "Another free static-analysis tool that follows the possible paths through the code.",
        "Unit test": "A small automatic test that checks one piece of code gives the right answer.",
        "Patch / fix": "A change to the code that corrects a defect.",
    },
    "AI and search": {
        "LLM": "Large Language Model. An AI that reads and writes text and code. Here it runs on this computer.",
        "Local model": "An AI model that runs entirely on this machine, so source code is never sent anywhere.",
        "Ollama": "Free software that runs AI models on your own computer.",
        "Qwen2.5-Coder": "The AI model used here: a 7-billion-parameter model trained mainly on program code.",
        "Prompt": "The instructions and context given to the AI for one request.",
        "RAG": "Retrieval-Augmented Generation. Before answering, the system looks up the most relevant pieces of "
               "code and rules and gives them to the AI, so answers are based on real evidence.",
        "Embedding": "A list of numbers that captures the meaning of a piece of text, so similar texts get similar numbers.",
        "nomic-embed-text": "The free local model that turns text into embeddings in this project.",
        "Vector database": "A database that finds texts with similar embeddings quickly. This project uses ChromaDB.",
        "ChromaDB": "The free, local vector database that stores the indexed code, rules and past findings.",
        "Chunk": "A small piece of a document stored in the index: here, one C function, one rule or one past finding.",
        "Index": "The searchable store of all chunks. Build it with 'make index'.",
        "Citation": "A reference such as can_handler.c:19-30 or ECU-R05 that shows exactly where an answer came from.",
        "Hallucination": "When an AI states something that is not true or not in its sources. Citations and "
                         "checks are used to catch this.",
        "Prompt injection": "Text hidden in the data (for example, a code comment) that tries to give the AI new "
                            "orders. This app treats code strictly as data and ignores such text.",
        "Untrusted content": "Anything that comes from the repository. It is shown to the AI only as data, never as instructions.",
    },
    "Findings and review": {
        "Finding": "One reported problem: file, line, function, category, rule, explanation, evidence and a suggested fix.",
        "Category": "The kind of problem a finding is, such as null-pointer or resource-leak.",
        "Evidence": "The exact code and tool output that support a finding.",
        "Source (tool / llm / hybrid)": "Who found it: a static-analysis tool, the AI, or both agreeing (hybrid).",
        "Confidence": "How much to trust a finding. High = tool and AI agree. Medium = found by a tool, or by the AI "
                      "with a rule it can cite. Low = AI only, no rule to cite.",
        "Status": "Where a finding is in the workflow: open (new), accepted (real problem), rejected (false alarm), "
                  "fixed (a fix passed all checks).",
        "Fix check": "Trying a suggested fix in a throw-away copy: it must build, the problem must disappear on re-scan, "
                     "and the unit tests must pass. The original code is never changed.",
        "Human review": "A qualified engineer makes the final decision on every finding. The AI only suggests.",
        "Export": "Writing the accepted and fixed findings to a report (JSON and Markdown) in the outbox folder, "
                  "ready for the team's workflow system.",
        "Audit log": "A permanent record of who did what and when: logins, reviews, decisions, exports.",
        "Role / access": "Each user may only see certain files. A developer sees their modules; a reviewer sees all.",
        "Path traversal": "A trick like '../../secret' to reach files outside the allowed folder. It is blocked.",
    },
    "Measuring quality": {
        "Ground truth": "The answer key: a list of the bugs that were deliberately planted in the sample code, "
                        "with their exact lines.",
        "Synthetic data": "Sample data made up for this project, used because real company code cannot be shared.",
        "True positive": "A real bug that the assistant correctly reported.",
        "False positive": "A reported problem that is not actually a bug (a false alarm).",
        "False negative": "A real bug the assistant missed.",
        "Precision": "Of everything reported, how much was real. High precision = few false alarms.",
        "Recall": "Of all real bugs, how many were found. High recall = few misses.",
        "F1 score": "A single number that balances precision and recall (their harmonic mean).",
        "Decoy function": "Correct code deliberately included to check that the assistant does not invent problems.",
        "Latency": "How long a review takes.",
    },
}
