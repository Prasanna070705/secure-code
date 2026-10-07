#ifndef PWM_MOTOR_H
#define PWM_MOTOR_H

#include "ecu_types.h"

typedef struct {
    uint32_t period_ticks;
    uint16_t duty_permille;
    uint16_t freq_hz;
} pwm_channel_t;

ecu_status_t pwm_set_frequency(pwm_channel_t *ch, uint32_t timer_clock_hz, uint16_t freq_hz);
uint16_t     pwm_compare_value(const pwm_channel_t *ch);
uint16_t     pwm_limit_duty(uint16_t requested_permille);
uint16_t     pwm_ramp(uint16_t current, uint16_t target, uint16_t step);

#endif
