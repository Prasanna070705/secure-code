#include "check.h"
#include "../can_handler.h"

int main(void)
{
    can_frame_t f = { 0x1A0u, 2u, { 0x10u, 0x27u } };   /* 0x2710 = 10000 -> 100 km/h */

    can_init();
    CHECK(can_store_frame(0u, &f) == ECU_OK);
    CHECK(can_frame_count() == 1u);
    CHECK(can_get_frame(0x1A0u) != NULL);
    CHECK(can_extract_signal(&f, 0u, 16u) == 10000u);
    CHECK(can_process_speed() == 100u);
    CHECK(can_store_frame(0u, NULL) == ECU_ERR_PARAM);
    puts("test_can_handler ok");
    return 0;
}
