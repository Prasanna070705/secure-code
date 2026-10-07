#include "../std_testcase.h"
void func_1()
{
    int * data;
    int dataUninitArray[10];
    data = dataUninitArray;
    ;
    {
        int i;
        for(i=0; i<10; i++)
        {
            printIntLine(data[i]);
        }
    }
}
