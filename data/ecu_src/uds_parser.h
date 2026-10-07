#ifndef UDS_PARSER_H
#define UDS_PARSER_H

#include "ecu_types.h"

#define UDS_MAX_RESP 32u

typedef enum {
    UDS_SEC_LOCKED = 0,
    UDS_SEC_SEED_SENT,
    UDS_SEC_UNLOCKED
} uds_sec_state_t;

typedef struct {
    uint16_t       did;
    const char    *name;
    uint8_t        len;
    const uint8_t *value;
} uds_did_entry_t;

void                   uds_init(void);
const uds_did_entry_t *uds_find_did(uint16_t did);
ecu_status_t           uds_read_did(uint16_t did, uint8_t *resp, uint8_t *resp_len);
ecu_status_t           uds_echo(const uint8_t *req, uint8_t req_len, uint8_t *resp);
void                   uds_set_session_name(const char *name);
const char            *uds_session_name(void);
uint32_t               uds_request_seed(void);
ecu_status_t           uds_send_key(uint32_t key);
uds_sec_state_t        uds_security_state(void);
uint8_t                uds_frame_length(uint8_t header_len, uint8_t payload_len);

#endif
