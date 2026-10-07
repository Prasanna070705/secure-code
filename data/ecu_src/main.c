/*
 * Host-build entry point: runs one simulated scheduler cycle of the ECU.
 */
#include <stdio.h>
#include "can_handler.h"
#include "sensor_adc.h"
#include "uds_parser.h"
#include "state_machine.h"
#include "nvm_storage.h"
#include "pwm_motor.h"
#include "watchdog.h"

int main(void)
{
    pwm_channel_t fan = { 0u, 0u, 0u };
    const uint8_t calib[4] = { 1u, 2u, 3u, 4u };
    uint32_t now_ms = 0u;

    can_init();
    uds_init();
    sm_init();
    wdg_init();
    wdg_register(0u, 100u);

    (void)sm_handle_event(EV_POWER_ON);
    (void)sm_handle_event(EV_START);

    for (uint16_t i = 0u; i < 32u; i++) {
        adc_push_sample((uint16_t)(1000u + i));
    }

    (void)pwm_set_frequency(&fan, 16000000u, 20000u);
    fan.duty_permille = pwm_limit_duty(600u);

    nvm_write_block(".", 1u, calib, sizeof(calib));

    now_ms += 10u;
    wdg_alive(0u, now_ms);
    wdg_service(now_ms);

    printf("state=%d adc=%u compare=%u kicks=%u\n",
           (int)sm_state(), (unsigned)adc_raw_to_millivolts(1000u),
           (unsigned)pwm_compare_value(&fan), (unsigned)wdg_kick_count());
    return 0;
}
