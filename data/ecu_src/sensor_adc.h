#ifndef SENSOR_ADC_H
#define SENSOR_ADC_H

#include "ecu_types.h"

#define ADC_FILTER_LEN 16u
#define ADC_MAX_RAW    4095u

typedef enum {
    SENSOR_TEMP = 0,
    SENSOR_PRESSURE,
    SENSOR_VOLTAGE,
    SENSOR_CURRENT
} sensor_kind_t;

void     adc_push_sample(uint16_t raw);
uint16_t adc_filtered_value(void);
int16_t  adc_window_sum(void);
uint16_t adc_raw_to_millivolts(uint16_t raw);
int32_t  adc_scale_for_sensor(sensor_kind_t kind, uint16_t millivolts);
uint16_t adc_peak(void);

#endif
