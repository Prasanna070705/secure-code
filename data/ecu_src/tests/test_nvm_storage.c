#include <string.h>
#include "check.h"
#include "../nvm_storage.h"

int main(void)
{
    const uint8_t data[4] = { 9u, 8u, 7u, 6u };
    uint8_t out[4] = { 0u };
    char label[32];

    CHECK(nvm_write_block("build", 7u, data, sizeof(data)) == ECU_OK);
    CHECK(nvm_read_block("build", 7u, out, sizeof(out)) == ECU_OK);
    CHECK(memcmp(data, out, sizeof(data)) == 0);
    CHECK(nvm_write_block(NULL, 7u, data, sizeof(data)) == ECU_ERR_PARAM);
    nvm_block_label(label, "ecu", 7u);
    CHECK(strcmp(label, "ecu-block-7") == 0);
    puts("test_nvm_storage ok");
    return 0;
}
