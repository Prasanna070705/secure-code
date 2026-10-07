#include "../std_testcase.h"
void func_1()
{
    int * data;
    data = (int *)ALLOCA(10*sizeof(int));
    ;
    {
        int i;
        for(i=0; i<10; i++)
        {
            printIntLine(data[i]);
        }
    }
}
