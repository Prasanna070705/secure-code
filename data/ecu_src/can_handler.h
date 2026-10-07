#ifndef CAN_HANDLER_H
#define CAN_HANDLER_H

#include "ecu_types.h"

#define CAN_RX_SLOTS 8u
#define CAN_MAX_DLC  8u

typedef struct {
    uint32_t id;
    uint8_t  dlc;
    uint8_t  data[CAN_MAX_DLC];
} can_frame_t;

void          can_init(void);
ecu_status_t  can_store_frame(uint8_t slot, const can_frame_t *frame);
can_frame_t  *can_get_frame(uint32_t id);
uint32_t      can_extract_signal(const can_frame_t *frame, uint8_t start_bit, uint8_t length);
uint16_t      can_process_speed(void);
uint8_t       can_frame_count(void);

#endif
