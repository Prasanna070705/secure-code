#include "../std_testcase.h"
static void func_1()
{
    char data;
    data = ' ';
    data = -2;
    {
        --data;
        char result = data;
        printHexCharLine(result);
    }
}
static void func_2()
{
    char data;
    data = ' ';
    data = (char)RAND32();
    if (data > CHAR_MIN)
    {
        --data;
        char result = data;
        printHexCharLine(result);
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
