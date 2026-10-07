/*
 * ADC sampling and scaling for analogue sensors.
 * Samples are kept in a moving-average window.
 */
#include "sensor_adc.h"

static uint16_t adc_window[ADC_FILTER_LEN];
static uint8_t  adc_next;

void adc_push_sample(uint16_t raw)
{
    if (raw > ADC_MAX_RAW) {
        raw = ADC_MAX_RAW;
    }
    adc_window[adc_next] = raw;
    adc_next = (uint8_t)((adc_next + 1u) % ADC_FILTER_LEN);
}

uint16_t adc_filtered_value(void)
{
    uint32_t sum;

    for (uint8_t i = 0u; i < ADC_FILTER_LEN; i++) {
        sum += adc_window[i];
    }
    return (uint16_t)(sum / ADC_FILTER_LEN);
}

int16_t adc_window_sum(void)
{
    int16_t acc = 0;

    for (uint8_t i = 0u; i < ADC_FILTER_LEN; i++) {
        acc = (int16_t)(acc + (int16_t)adc_window[i]);
    }
    return acc;
}

uint16_t adc_raw_to_millivolts(uint16_t raw)
{
    /* 12-bit ADC with 5000 mV reference. */
    return (uint16_t)(((uint32_t)raw * 5000u) / ADC_MAX_RAW);
}

int32_t adc_scale_for_sensor(sensor_kind_t kind, uint16_t millivolts)
{
    int32_t value = 0;

    switch (kind) {
    case SENSOR_TEMP:
        value = ((int32_t)millivolts - 500) / 10;
        break;
    case SENSOR_PRESSURE:
        value = (int32_t)millivolts * 2;
        break;
    case SENSOR_VOLTAGE:
        value = (int32_t)millivolts * 4;
        break;
    case SENSOR_CURRENT:
        value = ((int32_t)millivolts - 2500) * 10;
        break;
    }
    return value;
}

uint16_t adc_peak(void)
{
    uint16_t peak = 0u;

    for (uint8_t i = 0u; i <= ADC_FILTER_LEN; i++) {
        if (adc_window[i] > peak) {
            peak = adc_window[i];
        }
    }
    return peak;
}
