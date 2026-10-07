#include "../std_testcase.h"
#include <wchar.h>
void func_1()
{
    int * data;
    data = NULL;
    data = (int *)realloc(data, 1*sizeof(int));
    data[0] = 5;
    printIntLine(data[0]);
    free(data);
}
