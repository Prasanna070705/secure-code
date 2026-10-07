#include "../std_testcase.h"
void func_1()
{
    double * data;
    double dataUninitArray[10];
    data = dataUninitArray;
    {
        int i;
        for(i=0; i<(10/2); i++)
        {
            data[i] = (double)i;
        }
    }
    {
        int i;
        for(i=0; i<10; i++)
        {
            printDoubleLine(data[i]);
        }
    }
}
