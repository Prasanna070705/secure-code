/*
 * Diagnostic Trouble Code (DTC) manager: stores, ages and reports fault codes.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../ecu_types.h"

#define DTC_MAX 10u

typedef enum { DTC_PENDING = 0, DTC_CONFIRMED, DTC_AGED } dtc_status_t;

typedef struct {
    uint32_t     code;
    dtc_status_t status;
    uint8_t      occurrences;
} dtc_entry_t;

static dtc_entry_t dtc_table[DTC_MAX];
static uint8_t     dtc_count;

ecu_status_t dtc_report(uint32_t code)
{
    for (uint8_t i = 0u; i < dtc_count; i++) {
        if (dtc_table[i].code == code) {
            dtc_table[i].occurrences++;
            if (dtc_table[i].occurrences >= 3u) {
                dtc_table[i].status = DTC_CONFIRMED;
            }
            return ECU_OK;
        }
    }
    if (dtc_count >= DTC_MAX) {
        return ECU_ERR_RANGE;
    }
    dtc_table[dtc_count].code = code;
    dtc_table[dtc_count].status = DTC_PENDING;
    dtc_table[dtc_count].occurrences = 1u;
    dtc_count++;
    return ECU_OK;
}

const char *dtc_status_name(dtc_status_t st)
{
    const char *name = "UNKNOWN";

    switch (st) {
    case DTC_PENDING:
        name = "PENDING";
        break;
    case DTC_CONFIRMED:
        name = "CONFIRMED";
        break;
    case DTC_AGED:
        name = "AGED";
        break;
    }
    return name;
}

char *dtc_format_list(void)
{
    char *text = (char *)malloc(DTC_MAX * 24u);

    if (text == NULL) {
        return NULL;
    }
    text[0] = '\0';
    for (uint8_t i = 0u; i < dtc_count; i++) {
        char line[24];
        (void)snprintf(line, sizeof(line), "P%04X %s\n", (unsigned)dtc_table[i].code, dtc_status_name(dtc_table[i].status));
        strcat(text, line);
    }
    return text;
}

ecu_status_t dtc_export(const char *path)
{
    char *text = dtc_format_list();
    FILE *fp;

    if (text == NULL) {
        return ECU_ERR_NOMEM;
    }
    fp = fopen(path, "w");
    if (fp == NULL) {
        return ECU_ERR_IO;
    }
    (void)fputs(text, fp);
    (void)fclose(fp);
    free(text);
    return ECU_OK;
}
