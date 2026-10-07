#ifndef STATE_MACHINE_H
#define STATE_MACHINE_H

#include "ecu_types.h"

typedef enum {
    SM_INIT = 0,
    SM_STANDBY,
    SM_RUNNING,
    SM_FAULT,
    SM_SHUTDOWN
} sm_state_t;

typedef enum {
    EV_POWER_ON = 0,
    EV_START,
    EV_STOP,
    EV_FAULT_DETECTED,
    EV_FAULT_CLEARED,
    EV_POWER_OFF
} sm_event_t;

void       sm_init(void);
sm_state_t sm_state(void);
bool       sm_fault_latched(void);
sm_state_t sm_next_state(sm_state_t current, sm_event_t event);
sm_state_t sm_handle_event(sm_event_t event);
uint8_t    sm_led_pattern(sm_state_t state);

#endif
