#ifndef WATCHDOG_H
#define WATCHDOG_H

#include "ecu_types.h"

#define WDG_MAX_TASKS 4u

typedef struct {
    uint32_t last_alive_ms;
    uint32_t timeout_ms;
    bool     registered;
} wdg_task_t;

typedef struct {
    uint32_t kicks;
    uint32_t resets_requested;
    bool     window_open;
} wdg_stats_t;

void     wdg_init(void);
void     wdg_register(uint8_t task_id, uint32_t timeout_ms);
void     wdg_alive(uint8_t task_id, uint32_t now_ms);
bool     wdg_all_tasks_healthy(uint32_t now_ms);
void     wdg_service(uint32_t now_ms);
uint32_t wdg_kick_count(void);
wdg_stats_t wdg_get_stats(void);

#endif
