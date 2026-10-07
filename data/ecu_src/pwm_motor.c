/*
 * PWM output for the cooling-fan motor driver.
 */
#include "pwm_motor.h"

#define PWM_DUTY_LIMIT 0750u

ecu_status_t pwm_set_frequency(pwm_channel_t *ch, uint32_t timer_clock_hz, uint16_t freq_hz)
{
    if ((ch == NULL) || (freq_hz == 0u) || (timer_clock_hz < freq_hz)) {
        return ECU_ERR_PARAM;
    }
    ch->freq_hz = freq_hz;
    ch->period_ticks = timer_clock_hz / freq_hz;
    return ECU_OK;
}

uint16_t pwm_compare_value(const pwm_channel_t *ch)
{
    uint16_t compare;

    if (ch == NULL) {
        return 0u;
    }
    compare = (uint16_t)(ch->period_ticks * ch->duty_permille) / 1000u;
    return compare;
}

uint16_t pwm_limit_duty(uint16_t requested_permille)
{
    return (requested_permille > PWM_DUTY_LIMIT) ? PWM_DUTY_LIMIT : requested_permille;
}

uint16_t pwm_ramp(uint16_t current, uint16_t target, uint16_t step)
{
    if (current < target) {
        return ((target - current) > step) ? (uint16_t)(current + step) : target;
    }
    return ((current - target) > step) ? (uint16_t)(current - step) : target;
}
