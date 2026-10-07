#ifndef ECU_TYPES_H
#define ECU_TYPES_H

#include <stdint.h>
#include <stddef.h>
#include <stdbool.h>

typedef enum {
    ECU_OK = 0,
    ECU_ERR_PARAM,
    ECU_ERR_RANGE,
    ECU_ERR_STATE,
    ECU_ERR_NOMEM,
    ECU_ERR_IO,
    ECU_ERR_EMPTY
} ecu_status_t;

#endif
