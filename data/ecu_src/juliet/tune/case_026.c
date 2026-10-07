#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    int * data;
    data = NULL;
    data = (int *)ALLOCA(100*sizeof(int));
    data[0] = 5;
    printIntLine(data[0]);
    ;
}
static void func_2()
{
    int * data;
    data = NULL;
    data = (int *)malloc(100*sizeof(int));
    if (data == NULL) {exit(-1);}
    data[0] = 5;
    printIntLine(data[0]);
    free(data);
}
void func_3()
{
    func_1();
    func_2();
}
