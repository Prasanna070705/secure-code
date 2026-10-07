#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    wchar_t * data;
    data = L"func_2";
    printWcharLine(data[0]);
}
static void func_3()
{
    wchar_t * data;
    data = NULL;
    if (data != NULL)
    {
        printWcharLine(data[0]);
    }
    else
    {
        printLine("data is NULL");
    }
}
void func_4()
{
    func_1();
    func_3();
}
