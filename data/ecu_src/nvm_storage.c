/*
 * Non-volatile memory emulation. Blocks are persisted as files so the
 * module can be exercised on a host PC during development.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "nvm_storage.h"
#include "crc_util.h"

static void nvm_block_path(char *out, size_t out_len, const char *dir, uint8_t block_id)
{
    (void)snprintf(out, out_len, "%s/block_%03u.bin", dir, (unsigned)block_id);
}

ecu_status_t nvm_write_block(const char *dir, uint8_t block_id, const uint8_t *data, size_t len)
{
    char     path[NVM_PATH_MAX];
    uint8_t *frame;
    FILE    *fp;
    uint16_t crc;

    if ((dir == NULL) || (data == NULL) || (len > NVM_BLOCK_SIZE)) {
        return ECU_ERR_PARAM;
    }
    frame = (uint8_t *)malloc(len + 2u);
    if (frame == NULL) {
        return ECU_ERR_NOMEM;
    }
    (void)memcpy(frame, data, len);
    crc = crc16_ccitt(data, len);
    frame[len]      = (uint8_t)(crc >> 8);
    frame[len + 1u] = (uint8_t)(crc & 0xFFu);

    nvm_block_path(path, sizeof(path), dir, block_id);
    fp = fopen(path, "wb");
    if (fp == NULL) {
        return ECU_ERR_IO;
    }
    if (fwrite(frame, 1u, len + 2u, fp) != (len + 2u)) {
        free(frame);
        (void)fclose(fp);
        return ECU_ERR_IO;
    }
    free(frame);
    (void)fclose(fp);
    return ECU_OK;
}

ecu_status_t nvm_read_block(const char *dir, uint8_t block_id, uint8_t *out, size_t len)
{
    char     path[NVM_PATH_MAX];
    uint8_t  frame[NVM_BLOCK_SIZE + 2u];
    FILE    *fp;
    uint16_t stored;

    if ((dir == NULL) || (out == NULL) || (len > NVM_BLOCK_SIZE)) {
        return ECU_ERR_PARAM;
    }
    nvm_block_path(path, sizeof(path), dir, block_id);
    fp = fopen(path, "rb");
    if (fp == NULL) {
        return ECU_ERR_IO;
    }
    if (fread(frame, 1u, len + 2u, fp) != (len + 2u)) {
        return ECU_ERR_IO;
    }
    (void)fclose(fp);
    stored = (uint16_t)(((uint16_t)frame[len] << 8) | frame[len + 1u]);
    if (stored != crc16_ccitt(frame, len)) {
        return ECU_ERR_IO;
    }
    (void)memcpy(out, frame, len);
    return ECU_OK;
}

ecu_status_t nvm_backup_block(const char *dir, uint8_t block_id)
{
    uint8_t *copy = (uint8_t *)malloc(NVM_BLOCK_SIZE);
    char     path[NVM_PATH_MAX];
    ecu_status_t st;

    copy[0] = 0u;
    st = nvm_read_block(dir, block_id, copy, NVM_BLOCK_SIZE);
    if (st == ECU_OK) {
        nvm_block_path(path, sizeof(path), dir, (uint8_t)(block_id + 100u));
        st = nvm_write_block(dir, (uint8_t)(block_id + 100u), copy, NVM_BLOCK_SIZE);
    }
    free(copy);
    return st;
}

void nvm_block_label(char *out, const char *owner, uint8_t block_id)
{
    sprintf(out, "%s-block-%u", owner, (unsigned)block_id);
}
