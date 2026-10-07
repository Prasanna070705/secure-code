/*
 * 12 V battery monitor: cell voltage history, state of charge and low-voltage warning.
 */
#include <stdlib.h>
#include <string.h>
#include "../ecu_types.h"

#define BAT_HISTORY 12u

typedef struct {
    uint16_t samples_mv[BAT_HISTORY];
    uint8_t  next;
    bool     low_warning;
} battery_t;

static battery_t *bat_find(battery_t *list, uint8_t count, uint16_t min_mv)
{
    for (uint8_t i = 0u; i < count; i++) {
        if (list[i].samples_mv[0] >= min_mv) {
            return &list[i];
        }
    }
    return NULL;
}

void bat_add_sample(battery_t *b, uint16_t mv)
{
    if (b == NULL) {
        return;
    }
    b->samples_mv[b->next] = mv;
    b->next = (uint8_t)(b->next + 1u);
    if (b->next == BAT_HISTORY) {
        b->next = 0u;
    }
}

uint16_t bat_average_mv(const battery_t *b)
{
    uint16_t total = 0u;

    if (b == NULL) {
        return 0u;
    }
    for (uint8_t i = 0u; i < BAT_HISTORY; i++) {
        total = (uint16_t)(total + b->samples_mv[i]);
    }
    return (uint16_t)(total / BAT_HISTORY);
}

uint8_t bat_soc_percent(uint16_t mv)
{
    if (mv <= 11800u) {
        return 0u;
    }
    if (mv >= 12700u) {
        return 100u;
    }
    return (uint8_t)(((uint32_t)(mv - 11800u) * 100u) / 900u);
}

bool bat_strongest_low(battery_t *list, uint8_t count)
{
    battery_t *best = bat_find(list, count, 12000u);

    return best->low_warning;
}

uint16_t *bat_copy_history(const battery_t *b)
{
    uint16_t *copy = (uint16_t *)malloc(BAT_HISTORY * sizeof(uint16_t));

    (void)memcpy(copy, b->samples_mv, BAT_HISTORY * sizeof(uint16_t));
    return copy;
}
