#include "../std_testcase.h"
void func_1()
{
    int data;
    data = 0;
    fscanf(stdin, "%d", &data);
    {
        data--;
        int result = data;
        printIntLine(result);
    }
}
