#include "check.h"
#include "../pwm_motor.h"

int main(void)
{
    pwm_channel_t ch = { 0u, 0u, 0u };

    CHECK(pwm_set_frequency(&ch, 16000000u, 20000u) == ECU_OK);
    CHECK(ch.period_ticks == 800u);
    ch.duty_permille = 50u;
    CHECK(pwm_compare_value(&ch) == 40u);
    CHECK(pwm_set_frequency(&ch, 16000000u, 0u) == ECU_ERR_PARAM);
    CHECK(pwm_ramp(100u, 200u, 30u) == 130u);
    CHECK(pwm_ramp(200u, 190u, 30u) == 190u);
    puts("test_pwm_motor ok");
    return 0;
}
