#include "../std_testcase.h"
void func_1()
{
    short data;
    data = 0;
    fscanf (stdin, "%hd", &data);
    {
        --data;
        short result = data;
        printIntLine(result);
    }
}
