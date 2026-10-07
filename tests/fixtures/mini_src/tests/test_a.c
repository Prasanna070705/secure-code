#include <stdio.h>
#include "../a.h"

int main(void)
{
    if (make_value() != 5) {
        puts("FAIL");
        return 1;
    }
    return 0;
}
