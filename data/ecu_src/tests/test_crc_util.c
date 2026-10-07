#include "check.h"
#include "../crc_util.h"

int main(void)
{
    const uint8_t msg[] = { '1', '2', '3', '4', '5', '6', '7', '8', '9' };

    CHECK(crc16_ccitt(msg, sizeof(msg)) == 0x29B1u);
    CHECK(crc8_sae_j1850(msg, sizeof(msg)) == 0x4Bu);
    CHECK(crc16_verify(msg, sizeof(msg), 0x29B1u));
    puts("test_crc_util ok");
    return 0;
}
