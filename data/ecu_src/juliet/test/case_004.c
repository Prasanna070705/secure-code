#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    twoIntsStruct * data;
    twoIntsStruct tmpData;
    {
        tmpData.intOne = 0;
        tmpData.intTwo = 0;
        data = &tmpData;
    }
    printIntLine(data->intOne);
}
static void func_2()
{
    twoIntsStruct * data;
    data = NULL;
    if (data != NULL)
    {
        printIntLine(data->intOne);
    }
    else
    {
        printLine("data is NULL");
    }
}
void func_3()
{
    func_1();
    func_2();
}
