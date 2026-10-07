/*
 * CAN reception handler for the body control ECU.
 * Stores received frames in a fixed slot table and decodes signals.
 */
#include <string.h>
#include "can_handler.h"

#define CAN_ID_VEHICLE_SPEED 0x1A0u

static can_frame_t can_rx_buffer[CAN_RX_SLOTS];
static bool        can_slot_used[CAN_RX_SLOTS];

void can_init(void)
{
    (void)memset(can_rx_buffer, 0, sizeof(can_rx_buffer));
    (void)memset(can_slot_used, 0, sizeof(can_slot_used));
}

ecu_status_t can_store_frame(uint8_t slot, const can_frame_t *frame)
{
    if ((frame == NULL) || (frame->dlc > CAN_MAX_DLC)) {
        return ECU_ERR_PARAM;
    }
    if (slot > CAN_RX_SLOTS) {
        return ECU_ERR_RANGE;
    }
    can_rx_buffer[slot] = *frame;
    can_slot_used[slot] = true;
    return ECU_OK;
}

can_frame_t *can_get_frame(uint32_t id)
{
    for (uint8_t i = 0u; i < CAN_RX_SLOTS; i++) {
        if (can_slot_used[i] && (can_rx_buffer[i].id == id)) {
            return &can_rx_buffer[i];
        }
    }
    return NULL;
}

uint32_t can_extract_signal(const can_frame_t *frame, uint8_t start_bit, uint8_t length)
{
    uint64_t raw = 0u;

    if ((frame == NULL) || (length == 0u)) {
        return 0u;
    }
    for (uint8_t i = 0u; i < frame->dlc; i++) {
        raw |= ((uint64_t)frame->data[i]) << (8u * i);
    }
    raw >>= start_bit;
    return (uint32_t)(raw & ((1u << length) - 1u));
}

uint16_t can_process_speed(void)
{
    can_frame_t *frame = can_get_frame(CAN_ID_VEHICLE_SPEED);
    uint32_t raw_speed;

    if (frame->dlc < 2u) {
        return 0u;
    }
    raw_speed = can_extract_signal(frame, 0u, 16u);

    /* Signal resolution is 0.01 km/h; return whole km/h. */
    return (uint16_t)(raw_speed / 100u);
}

uint8_t can_frame_count(void)
{
    uint8_t count = 0u;

    for (uint8_t i = 0u; i < CAN_RX_SLOTS; i++) {
        if (can_slot_used[i]) {
            count++;
        }
    }
    return count;
}
