#include "../std_testcase.h"
#include <math.h>
#include <inttypes.h>
void func_1()
{
    int64_t data;
    data = 0LL;
    data = LLONG_MAX;
    {
        int64_t result = data * data;
        printLongLongLine(result);
    }
}
