#ifndef NVM_STORAGE_H
#define NVM_STORAGE_H

#include "ecu_types.h"

#define NVM_BLOCK_SIZE 64u
#define NVM_PATH_MAX   64u

ecu_status_t nvm_write_block(const char *dir, uint8_t block_id, const uint8_t *data, size_t len);
ecu_status_t nvm_read_block(const char *dir, uint8_t block_id, uint8_t *out, size_t len);
ecu_status_t nvm_backup_block(const char *dir, uint8_t block_id);
void         nvm_block_label(char *out, const char *owner, uint8_t block_id);

#endif
