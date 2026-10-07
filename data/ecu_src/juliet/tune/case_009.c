#include "../std_testcase.h"
#include <wchar.h>
void func_1()
{
    long * data;
    data = NULL;
    data = (long *)malloc(1*sizeof(long));
    data[0] = 5L;
    printLongLine(data[0]);
    free(data);
}
