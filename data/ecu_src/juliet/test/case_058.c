#include "../std_testcase.h"
void func_1()
{
    int64_t data;
    data = 0LL;
    data = LLONG_MIN;
    {
        int64_t result = data - 1;
        printLongLongLine(result);
    }
}
