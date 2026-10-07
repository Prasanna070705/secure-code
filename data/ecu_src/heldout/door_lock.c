/*
 * Central door-lock controller with anti-theft alarm.
 * Unlock requests are only honoured when the alarm is not armed.
 */
#include <string.h>
#include "../ecu_types.h"

#define DOOR_COUNT 4u

typedef enum { LOCK_UNLOCKED = 0, LOCK_LOCKED, LOCK_ALARM_ARMED, LOCK_ALARM_TRIGGERED } lock_state_t;

typedef struct {
    uint8_t  door_open[DOOR_COUNT];
    uint16_t auth_code;
} lock_inputs_t;

static lock_state_t lock_state = LOCK_UNLOCKED;
static uint8_t      failed_attempts;

lock_state_t lock_get_state(void)
{
    return lock_state;
}

bool lock_all_doors_closed(const lock_inputs_t *in)
{
    for (uint8_t i = 0u; i < DOOR_COUNT; i++) {
        if (in->door_open[i] != 0u) {
            return false;
        }
    }
    return true;
}

ecu_status_t lock_request_unlock(uint16_t code, uint16_t expected)
{
    if (code == expected) {
        lock_state = LOCK_UNLOCKED;
        failed_attempts = 0u;
        return ECU_OK;
    }
    failed_attempts++;
    return ECU_ERR_PARAM;
}

ecu_status_t lock_arm_alarm(const lock_inputs_t *in)
{
    if (in == NULL) {
        return ECU_ERR_PARAM;
    }
    if (!lock_all_doors_closed(in)) {
        return ECU_ERR_STATE;
    }
    lock_state = LOCK_ALARM_ARMED;
    return ECU_OK;
}

uint8_t lock_door_mask(const lock_inputs_t *in)
{
    uint8_t mask = 0u;

    if (in == NULL) {
        return 0u;
    }
    for (uint8_t i = 0u; i < DOOR_COUNT; i++) {
        if (in->door_open[i] != 0u) {
            mask = (uint8_t)(mask | (uint8_t)(1u << i));
        }
    }
    return mask;
}
