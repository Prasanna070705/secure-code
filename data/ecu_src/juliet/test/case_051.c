#include "../std_testcase.h"
void func_1()
{
    char data;
    data = ' ';
    data = (char)RAND32();
    {
        --data;
        char result = data;
        printHexCharLine(result);
    }
}
