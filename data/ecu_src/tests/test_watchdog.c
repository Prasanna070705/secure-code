#include "check.h"
#include "../watchdog.h"

int main(void)
{
    wdg_init();
    wdg_register(0u, 100u);
    wdg_alive(0u, 50u);
    CHECK(wdg_all_tasks_healthy(100u));
    wdg_service(100u);
    CHECK(wdg_kick_count() == 1u);
    CHECK(!wdg_all_tasks_healthy(500u));
    puts("test_watchdog ok");
    return 0;
}
