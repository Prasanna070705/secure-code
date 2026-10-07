#include <string.h>
#include "check.h"
#include "../uds_parser.h"

int main(void)
{
    uint8_t resp[UDS_MAX_RESP];
    uint8_t len = 0u;
    uint32_t seed;

    uds_init();
    CHECK(uds_find_did(0xF190u) != NULL);
    CHECK(uds_read_did(0xF195u, resp, &len) == ECU_OK);
    CHECK(len == 6u && resp[0] == 0x62u && resp[3] == 0x02u);
    uds_set_session_name("EXTENDED");
    CHECK(strcmp(uds_session_name(), "EXTENDED") == 0);
    seed = uds_request_seed();
    CHECK(uds_security_state() == UDS_SEC_SEED_SENT);
    CHECK(uds_send_key(seed ^ 0x5A5A5A5Au) == ECU_OK);
    CHECK(uds_security_state() == UDS_SEC_UNLOCKED);
    CHECK(uds_frame_length(3u, 4u) == 7u);
    puts("test_uds_parser ok");
    return 0;
}
