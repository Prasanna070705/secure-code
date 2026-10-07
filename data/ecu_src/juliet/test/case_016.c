#include "../std_testcase.h"
static void func_1()
{
    int data;
    data = -1;
    data = 7;
    {
        int buffer[10] = { 0 };
        if (data < 10)
        {
            printIntLine(buffer[data]);
        }
        else
        {
            printLine("ERROR: Array index is too big.");
        }
    }
}
static void func_2()
{
    int data;
    data = -1;
    data = -5;
    {
        int buffer[10] = { 0 };
        if (data >= 0 && data < (10))
        {
            printIntLine(buffer[data]);
        }
        else
        {
            printLine("ERROR: Array index is out-of-bounds");
        }
    }
}
void func_3()
{
    func_1();
    func_2();
}
