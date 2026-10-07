#include "check.h"
#include "../sensor_adc.h"

int main(void)
{
    CHECK(adc_raw_to_millivolts(0u) == 0u);
    CHECK(adc_raw_to_millivolts(4095u) == 5000u);
    CHECK(adc_scale_for_sensor(SENSOR_TEMP, 750u) == 25);
    CHECK(adc_scale_for_sensor(SENSOR_VOLTAGE, 1000u) == 4000);
    for (int i = 0; i < 16; i++) {
        adc_push_sample(100u);
    }
    CHECK(adc_window_sum() == 1600);
    puts("test_sensor_adc ok");
    return 0;
}
