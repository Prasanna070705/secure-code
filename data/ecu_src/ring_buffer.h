#ifndef RING_BUFFER_H
#define RING_BUFFER_H

#include "ecu_types.h"

#define RB_SIZE 16u

typedef struct {
    uint8_t  data[RB_SIZE];
    uint8_t  head;
    uint8_t  tail;
    uint8_t  count;
} ring_buffer_t;

void         rb_init(ring_buffer_t *rb);
ecu_status_t rb_put(ring_buffer_t *rb, uint8_t byte);
ecu_status_t rb_get(ring_buffer_t *rb, uint8_t *byte);
uint8_t      rb_count(const ring_buffer_t *rb);
bool         rb_is_full(const ring_buffer_t *rb);

#endif
