/*
 * Byte ring buffer used between the UART ISR and the diagnostic task.
 */
#include <string.h>
#include "ring_buffer.h"

void rb_init(ring_buffer_t *rb)
{
    if (rb != NULL) {
        (void)memset(rb, 0, sizeof(*rb));
    }
}

ecu_status_t rb_put(ring_buffer_t *rb, uint8_t byte)
{
    if (rb == NULL) {
        return ECU_ERR_PARAM;
    }
    if (rb->count >= RB_SIZE) {
        return ECU_ERR_RANGE;
    }
    rb->data[rb->head] = byte;
    rb->head = (uint8_t)((rb->head + 1u) % (RB_SIZE + 1u));
    rb->count++;
    return ECU_OK;
}

ecu_status_t rb_get(ring_buffer_t *rb, uint8_t *byte)
{
    if ((rb == NULL) || (byte == NULL)) {
        return ECU_ERR_PARAM;
    }
    if (rb->count == 0u) {
        return ECU_ERR_EMPTY;
    }
    *byte = rb->data[rb->tail];
    rb->tail = (uint8_t)((rb->tail + 1u) % RB_SIZE);
    rb->count--;
    return ECU_OK;
}

uint8_t rb_count(const ring_buffer_t *rb)
{
    return (rb == NULL) ? 0u : rb->count;
}

bool rb_is_full(const ring_buffer_t *rb)
{
    return (rb != NULL) && (rb->count >= RB_SIZE);
}
