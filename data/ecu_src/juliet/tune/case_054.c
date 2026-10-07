#include "../std_testcase.h"
#include <math.h>
#include <inttypes.h>
static void func_1()
{
    int64_t data;
    data = 0LL;
    data = 2;
    {
        int64_t result = data * data;
        printLongLongLine(result);
    }
}
static void func_2()
{
    int64_t data;
    data = 0LL;
    data = LLONG_MAX;
    if (imaxabs((intmax_t)data) <= sqrtl(LLONG_MAX))
    {
        int64_t result = data * data;
        printLongLongLine(result);
    }
    else
    {
        printLine("data value is too large to perform arithmetic safely.");
    }
}
void func_3()
{
    func_1();
    func_2();
}
