#include "../std_testcase.h"
void func_1()
{
    short data;
    data = 0;
    fscanf (stdin, "%hd", &data);
    {
        short result = data + 1;
        printIntLine(result);
    }
}
