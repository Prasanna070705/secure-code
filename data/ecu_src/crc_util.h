#ifndef CRC_UTIL_H
#define CRC_UTIL_H

#include "ecu_types.h"

uint16_t crc16_ccitt(const uint8_t *data, size_t len);
uint8_t  crc8_sae_j1850(const uint8_t *data, size_t len);
bool     crc16_verify(const uint8_t *data, size_t len, uint16_t expected);

#endif
