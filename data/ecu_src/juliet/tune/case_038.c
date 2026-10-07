#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    int data;
    data = 5;
    printIntLine(data);
}
static void func_2()
{
    int data;
    ;
    data = 5;
    printIntLine(data);
}
void func_3()
{
    func_1();
    func_2();
}
