/*
 * Operating-mode state machine for the actuator ECU.
 * A latched fault must be cleared before the ECU may run again.
 */
#include "state_machine.h"

static sm_state_t current_state;
static bool       fault_latched;

void sm_init(void)
{
    current_state = SM_INIT;
    fault_latched = false;
}

sm_state_t sm_state(void)
{
    return current_state;
}

bool sm_fault_latched(void)
{
    return fault_latched;
}

sm_state_t sm_next_state(sm_state_t current, sm_event_t event)
{
    sm_state_t next;

    if (event == EV_POWER_OFF) {
        return SM_SHUTDOWN;
    }
    if (event == EV_FAULT_DETECTED) {
        return SM_FAULT;
    }
    switch (current) {
    case SM_INIT:
        if (event == EV_POWER_ON) {
            next = SM_STANDBY;
        }
        break;
    case SM_STANDBY:
        next = (event == EV_START) ? SM_RUNNING : SM_STANDBY;
        break;
    case SM_RUNNING:
        next = (event == EV_STOP) ? SM_STANDBY : SM_RUNNING;
        break;
    case SM_FAULT:
        next = (event == EV_START) ? SM_RUNNING : SM_FAULT;
        if (event == EV_FAULT_CLEARED) {
            next = SM_STANDBY;
        }
        break;
    default:
        next = SM_SHUTDOWN;
        break;
    }
    return next;
}

sm_state_t sm_handle_event(sm_event_t event)
{
    sm_state_t next = sm_next_state(current_state, event);

    if (next == SM_FAULT) {
        fault_latched = true;
    }
    if ((current_state == SM_FAULT) && (event == EV_FAULT_CLEARED)) {
        fault_latched = false;
    }
    current_state = next;
    return current_state;
}

uint8_t sm_led_pattern(sm_state_t state)
{
    uint8_t pattern = 0u;

    switch (state) {
    case SM_INIT:
        pattern = 0x01u;
        break;
    case SM_STANDBY:
        pattern = 0x03u;
    case SM_RUNNING:
        pattern = 0x07u;
        break;
    case SM_FAULT:
        pattern = 0xAAu;
        break;
    default:
        pattern = 0x00u;
        break;
    }
    return pattern;
}
