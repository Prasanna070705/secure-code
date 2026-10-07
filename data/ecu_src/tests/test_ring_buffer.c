#include "check.h"
#include "../ring_buffer.h"

int main(void)
{
    ring_buffer_t rb;
    uint8_t b = 0u;

    rb_init(&rb);
    CHECK(rb_get(&rb, &b) == ECU_ERR_EMPTY);
    CHECK(rb_put(&rb, 0x11u) == ECU_OK);
    CHECK(rb_put(&rb, 0x22u) == ECU_OK);
    CHECK(rb_count(&rb) == 2u);
    CHECK(rb_get(&rb, &b) == ECU_OK && b == 0x11u);
    CHECK(!rb_is_full(&rb));
    puts("test_ring_buffer ok");
    return 0;
}
