#include "check.h"
#include "../state_machine.h"

int main(void)
{
    sm_init();
    CHECK(sm_handle_event(EV_POWER_ON) == SM_STANDBY);
    CHECK(sm_handle_event(EV_START) == SM_RUNNING);
    CHECK(sm_handle_event(EV_FAULT_DETECTED) == SM_FAULT);
    CHECK(sm_fault_latched());
    CHECK(sm_handle_event(EV_FAULT_CLEARED) == SM_STANDBY);
    CHECK(!sm_fault_latched());
    CHECK(sm_led_pattern(SM_FAULT) == 0xAAu);
    CHECK(sm_led_pattern(SM_RUNNING) == 0x07u);
    puts("test_state_machine ok");
    return 0;
}
