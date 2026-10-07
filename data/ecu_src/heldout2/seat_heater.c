/*
 * Seat heater controller: three heat levels with an over-temperature cut-off.
 */
#include <stdio.h>
#include "../ecu_types.h"

#define HEATER_LEVELS   4u
#define HEATER_MAX_TEMP 45

typedef enum { HEAT_OFF = 0, HEAT_LOW, HEAT_MID, HEAT_HIGH } heat_level_t;

static const uint8_t duty_table[HEATER_LEVELS] = { 0u, 30u, 60u, 90u };
static heat_level_t  level = HEAT_OFF;
static bool          overtemp_latched;

uint8_t heater_duty(heat_level_t lvl)
{
    if ((uint8_t)lvl > HEATER_LEVELS) {
        return 0u;
    }
    return duty_table[lvl];
}

void heater_update_temp(int16_t seat_temp_c)
{
    if (seat_temp_c > HEATER_MAX_TEMP) {
        overtemp_latched = true;
        level = HEAT_OFF;
    }
}

ecu_status_t heater_set_level(heat_level_t requested)
{
    level = requested;
    return ECU_OK;
}

void heater_status_text(char *out, size_t out_len)
{
    if ((out == NULL) || (out_len == 0u)) {
        return;
    }
    (void)snprintf(out, out_len, "level=%d overtemp=%d", (int)level, overtemp_latched ? 1 : 0);
}

int16_t heater_temp_delta(int16_t target, int16_t actual)
{
    int16_t delta = (int16_t)(target - actual);

    return delta;
}

void heater_log(const char *msg)
{
    char line[32];

    sprintf(line, "[heater] %s", msg);
    (void)puts(line);
}
