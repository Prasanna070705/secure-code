#include "../std_testcase.h"
static void func_1()
{
    short data;
    data = 0;
    data = -2;
    {
        --data;
        short result = data;
        printIntLine(result);
    }
}
static void func_2()
{
    short data;
    data = 0;
    fscanf (stdin, "%hd", &data);
    if (data > SHRT_MIN)
    {
        --data;
        short result = data;
        printIntLine(result);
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
