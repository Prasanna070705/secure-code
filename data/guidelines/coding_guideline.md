# Internal C Coding Guideline for ECU Software (Synthetic)

> Synthetic internal guideline written for the CS4 pilot. Rule texts are our own paraphrases; MISRA C:2012 and CERT C are referenced by rule number only (their texts are copyrighted).

## ECU-R01: Check pointers before dereferencing

MISRA ref: MISRA C:2012 Dir 4.1, Rule 18.1
Category: null-pointer
Rationale: Any pointer that can legitimately be NULL - function parameters, lookup results, values returned by search helpers - must be compared against NULL before it is dereferenced. Dereferencing NULL on an ECU causes a hard fault and an unplanned reset.
Compliant example:
```c
entry = find(id);
if (entry == NULL) { return ECU_ERR_RANGE; }
use(entry->value);
```

## ECU-R02: Check every dynamic allocation result

MISRA ref: MISRA C:2012 Dir 4.12, Rule 21.3
Category: null-pointer
Rationale: Dynamic memory is discouraged on target. Where host-side or bootloader code uses malloc/calloc, the result must be checked for NULL before use and a defined error returned.
Compliant example:
```c
buf = malloc(n);
if (buf == NULL) { return ECU_ERR_NOMEM; }
```

## ECU-R03: Validate all external inputs

MISRA ref: MISRA C:2012 Dir 4.14
Category: out-of-bounds
Rationale: Data received from CAN, diagnostics, UART or NVM is untrusted. Lengths, indices and identifiers must be range-checked before use.
Compliant example:
```c
if (len > MAX_LEN) { return ECU_ERR_RANGE; }
```

## ECU-R04: No pointer arithmetic beyond the object

MISRA ref: MISRA C:2012 Rule 18.1
Category: out-of-bounds
Rationale: Pointer arithmetic must stay inside the array the pointer refers to. memcpy/memset source and destination ranges must both fit their objects.
Compliant example:
```c
if (n > sizeof(dst)) { return ECU_ERR_RANGE; }
(void)memcpy(dst, src, n);
```

## ECU-R05: Array indices must be strictly less than the array size

MISRA ref: MISRA C:2012 Rule 18.1
Category: out-of-bounds
Rationale: Bounds checks use '<' / '>=' against the element count. Off-by-one errors ('<=' in loops, '>' in guards, modulo SIZE+1 in wrap-around) write or read past the end of the array.
Compliant example:
```c
for (i = 0u; i < LEN; i++) { ... }
if (idx >= LEN) { return ECU_ERR_RANGE; }
head = (head + 1u) % LEN;
```

## ECU-R06: Use fixed-width integer types

MISRA ref: MISRA C:2012 Dir 4.6
Category: misra
Rationale: Use <stdint.h> types (uint8_t, int32_t, ...) instead of plain int/short/long so that sizes are explicit on every target.
Compliant example:
```c
uint16_t speed_kph;
```

## ECU-R07: Initialise every variable before it is read

MISRA ref: MISRA C:2012 Rule 9.1
Category: uninitialised-var
Rationale: Automatic variables and every field of local structs must have a value on every path before they are read or returned. Initialise at declaration when in doubt.
Compliant example:
```c
uint32_t sum = 0u;
sm_state_t next = current;
wdg_stats_t s = stats;
```

## ECU-R08: Avoid implicit narrowing conversions

MISRA ref: MISRA C:2012 Rule 10.3
Category: misra
Rationale: Assigning a wider expression to a narrower type must be explicit and proven safe; silent truncation hides data loss.
Compliant example:
```c
uint8_t lo = (uint8_t)(value & 0xFFu);
```

## ECU-R09: Prevent integer overflow and wrap-around

MISRA ref: MISRA C:2012 Rule 12.4, CERT INT30-C/INT32-C
Category: integer-overflow
Rationale: Arithmetic must be performed in a type wide enough for the worst-case result, and casts to narrower types must happen after the operation, not before. Shift amounts must be smaller than the width of the shifted type.
Compliant example:
```c
uint32_t total = (uint32_t)a + (uint32_t)b;
mask = (length >= 32u) ? 0xFFFFFFFFu : ((1u << length) - 1u);
```

## ECU-R10: No division by zero

MISRA ref: MISRA C:2012 Dir 4.1
Category: integer-overflow
Rationale: Divisors coming from configuration or input must be checked against zero before dividing.
Compliant example:
```c
if (freq_hz == 0u) { return ECU_ERR_PARAM; }
```

## ECU-R11: Release resources on every exit path

MISRA ref: CERT FIO42-C, MEM31-C
Category: resource-leak
Rationale: Memory, file handles, locks and peripherals acquired in a function must be released on every return path, including error paths. Prefer a single cleanup section.
Compliant example:
```c
fp = fopen(p, "rb");
if (fp == NULL) { free(buf); return ECU_ERR_IO; }
...
(void)fclose(fp);
```

## ECU-R12: Close files and handles even when an operation fails

MISRA ref: CERT FIO42-C
Category: resource-leak
Rationale: A short read/write must still close the handle before returning an error.
Compliant example:
```c
if (fread(b, 1u, n, fp) != n) { (void)fclose(fp); return ECU_ERR_IO; }
```

## ECU-R13: Use or explicitly discard return values

MISRA ref: MISRA C:2012 Rule 17.7
Category: misra
Rationale: The value returned by a non-void function must be used. If it is intentionally ignored, cast the call to (void) so the decision is visible in review. Status codes of NVM, communication and safety functions must always be checked.
Compliant example:
```c
if (nvm_write_block(dir, id, d, n) != ECU_OK) { report_dtc(DTC_NVM); }
```

## ECU-R14: Every switch has a default clause

MISRA ref: MISRA C:2012 Rule 16.4
Category: misra
Rationale: A switch statement shall have a default label, even when all enum values are listed, to handle corrupted or out-of-range values defensively.
Compliant example:
```c
default:
    value = 0;
    break;
```

## ECU-R15: Every switch clause ends with break

MISRA ref: MISRA C:2012 Rule 16.3
Category: misra
Rationale: An unconditional break shall terminate every switch-clause. Unintended fall-through silently executes the next case.
Compliant example:
```c
case SM_STANDBY:
    pattern = 0x03u;
    break;
```

## ECU-R16: No octal constants

MISRA ref: MISRA C:2012 Rule 7.1
Category: misra
Rationale: Numeric constants with a leading zero are octal in C (0750 == 488). Write decimal or hexadecimal constants only.
Compliant example:
```c
#define PWM_DUTY_LIMIT 750u
```

## ECU-R17: State transitions must be validated

MISRA ref: ISO 26262-6 (design principles), ISO/SAE 21434
Category: invalid-state
Rationale: State machines (operating modes, security access, sessions) must only allow transitions defined in the design. Security-relevant steps such as seed/key must verify the preceding state; fault states may only be left via the defined recovery event.
Compliant example:
```c
if (sec_state != UDS_SEC_SEED_SENT) { return ECU_ERR_STATE; }
```

## ECU-R18: Watchdog servicing must reflect real health

MISRA ref: ISO 26262-6 (error detection)
Category: invalid-state
Rationale: The hardware watchdog may only be serviced when all supervised tasks are alive. Kicking the watchdog unconditionally hides hangs and defeats the safety mechanism.
Compliant example:
```c
if (wdg_all_tasks_healthy(now)) { wdg_hw_kick(); }
```

## ECU-R19: Single point of exit for safety-relevant functions

MISRA ref: MISRA C:2012 Rule 15.5 (advisory)
Category: misra
Rationale: Safety-relevant functions should have a single exit to simplify resource cleanup and review. Early returns are allowed for parameter checks.
Compliant example:
```c
ecu_status_t st = ECU_OK;
...
return st;
```

## ECU-R20: Banned unbounded string and memory functions

MISRA ref: MISRA C:2012 Rule 21.6, CERT STR31-C
Category: insecure-api
Rationale: strcpy, strcat, sprintf, gets and vsprintf shall not be used. Use bounded alternatives (snprintf, strncpy with explicit termination) with the destination size.
Compliant example:
```c
(void)snprintf(out, out_len, "%s-block-%u", owner, id);
```

## ECU-R21: No hard-coded secrets or keys

MISRA ref: ISO/SAE 21434 (RQ-10), CERT MSC41-C
Category: insecure-api
Rationale: Cryptographic keys, seeds masks and passwords must not be hard-coded in source; use the secure key store / HSM.
Compliant example:
```c
key = hsm_get_key(KEY_SLOT_SECACCESS);
```

## ECU-R22: Use cryptographically suitable randomness for security

MISRA ref: ISO/SAE 21434, CERT MSC30-C
Category: insecure-api
Rationale: Security access seeds must come from a TRNG/HSM, not from a linear congruential generator.
Compliant example:
```c
seed = hsm_random32();
```

## ECU-R23: Protect shared data accessed from ISRs

MISRA ref: MISRA C:2012 Dir 4.13
Category: invalid-state
Rationale: Variables shared between interrupt and task context must be volatile and accessed atomically or inside a critical section.
Compliant example:
```c
enter_critical(); count = rb.count; exit_critical();
```

## ECU-R24: No recursion

MISRA ref: MISRA C:2012 Rule 17.2
Category: misra
Rationale: Functions shall not call themselves directly or indirectly; stack usage must be statically bounded.
Compliant example:
```c
Use an iterative loop.
```

## ECU-R25: No unused code or variables

MISRA ref: MISRA C:2012 Rule 2.2
Category: misra
Rationale: Dead code and variables that are set but never used shall be removed; they hide logic errors.
Compliant example:
```c
Remove the unused 'path' variable.
```

## ECU-R26: Bitwise operations only on unsigned types

MISRA ref: MISRA C:2012 Rule 10.1
Category: misra
Rationale: Shift and bitwise operators shall only be applied to unsigned operands.
Compliant example:
```c
uint32_t m = (uint32_t)1u << n;
```

## ECU-R27: Explicit precedence with parentheses

MISRA ref: MISRA C:2012 Rule 12.1
Category: misra
Rationale: Use parentheses to make operator precedence explicit in mixed expressions.
Compliant example:
```c
if ((a == b) && (c > d)) {
```

## ECU-R28: CAN signals must check message presence and length

MISRA ref: Internal COM design rule
Category: null-pointer
Rationale: Before decoding a signal, the decoder must confirm the message was received (lookup not NULL) and that its DLC covers the signal.
Compliant example:
```c
if ((f == NULL) || (f->dlc < 2u)) { return SPEED_INVALID; }
```

## ECU-R29: Diagnostic responses must use negative response codes

MISRA ref: ISO 14229-1 (NRC handling)
Category: invalid-state
Rationale: Unsupported or out-of-range diagnostic requests must produce the correct negative response (e.g. 0x31 requestOutOfRange) instead of undefined behaviour.
Compliant example:
```c
if (entry == NULL) { return uds_nrc(0x31u); }
```

## ECU-R30: Suggested fixes must be compiled, tested and reviewed

MISRA ref: Internal review process
Category: misra
Rationale: No change proposed by a tool or assistant may be merged until it compiles without new warnings, passes unit tests, is re-scanned by static analysis and is approved by a qualified reviewer.
Compliant example:
```c
Run: make build && make test && cppcheck; then reviewer sign-off.
```
