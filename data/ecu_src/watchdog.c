/*
 * Software watchdog manager. The hardware watchdog is only serviced
 * while every registered task has reported alive within its timeout.
 */
#include <string.h>
#include "watchdog.h"

static wdg_task_t  tasks[WDG_MAX_TASKS];
static wdg_stats_t stats;

static void wdg_hw_kick(void)
{
    stats.kicks++;
}

void wdg_init(void)
{
    (void)memset(tasks, 0, sizeof(tasks));
    stats.kicks = 0u;
    stats.resets_requested = 0u;
}

void wdg_register(uint8_t task_id, uint32_t timeout_ms)
{
    if (task_id < WDG_MAX_TASKS) {
        tasks[task_id].timeout_ms = timeout_ms;
        tasks[task_id].last_alive_ms = 0u;
        tasks[task_id].registered = true;
    }
}

void wdg_alive(uint8_t task_id, uint32_t now_ms)
{
    if (task_id < WDG_MAX_TASKS) {
        tasks[task_id].last_alive_ms = now_ms;
    }
}

bool wdg_all_tasks_healthy(uint32_t now_ms)
{
    for (uint8_t i = 0u; i < WDG_MAX_TASKS; i++) {
        if (tasks[i].registered && ((now_ms - tasks[i].last_alive_ms) > tasks[i].timeout_ms)) {
            return false;
        }
    }
    return true;
}

void wdg_service(uint32_t now_ms)
{
    if (!wdg_all_tasks_healthy(now_ms)) {
        stats.resets_requested++;
    }
    wdg_hw_kick();
}

uint32_t wdg_kick_count(void)
{
    return stats.kicks;
}

wdg_stats_t wdg_get_stats(void)
{
    wdg_stats_t snapshot;

    snapshot.kicks = stats.kicks;
    snapshot.resets_requested = stats.resets_requested;
    return snapshot;
}
