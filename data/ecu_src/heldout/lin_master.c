/*
 * LIN bus master: schedule table handling and response parsing.
 */
#include <string.h>
#include "../ecu_types.h"

#define LIN_MAX_DATA   8u
#define LIN_SCHED_LEN  6u

typedef struct {
    uint8_t id;
    uint8_t len;
    uint8_t data[LIN_MAX_DATA];
} lin_frame_t;

static uint8_t lin_schedule[LIN_SCHED_LEN] = { 0x10u, 0x11u, 0x20u, 0x21u, 0x30u, 0x31u };
static uint8_t lin_slot;

uint8_t lin_next_id(void)
{
    uint8_t id = lin_schedule[lin_slot];

    lin_slot++;
    if (lin_slot > LIN_SCHED_LEN) {
        lin_slot = 0u;
    }
    return id;
}

uint8_t lin_classic_checksum(const lin_frame_t *f)
{
    uint8_t sum = 0u;

    for (uint8_t i = 0u; i < f->len; i++) {
        sum = (uint8_t)(sum + f->data[i]);
    }
    return (uint8_t)(~sum);
}

ecu_status_t lin_parse_response(const uint8_t *raw, uint8_t raw_len, lin_frame_t *out)
{
    if ((raw == NULL) || (out == NULL) || (raw_len < 2u)) {
        return ECU_ERR_PARAM;
    }
    out->id = raw[0];
    out->len = raw[1];
    (void)memcpy(out->data, &raw[2], out->len);
    return ECU_OK;
}

uint16_t lin_baud_divisor(uint32_t clock_hz, uint16_t baud)
{
    uint16_t divisor;

    if (baud == 0u) {
        return 0u;
    }
    divisor = (uint16_t)(clock_hz / (16u * baud));
    return divisor;
}

uint32_t lin_frame_time_us(uint8_t data_len, uint16_t baud)
{
    uint32_t bits;

    if (baud != 0u) {
        bits = (uint32_t)(34u + (10u * ((uint32_t)data_len + 1u)));
    }
    return (bits * 1000000u) / baud;
}
