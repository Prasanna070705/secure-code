#include "../std_testcase.h"
static void func_1()
{
    int * data;
    int dataUninitArray[10];
    data = dataUninitArray;
    {
        int i;
        for(i=0; i<10; i++)
        {
            data[i] = i;
        }
    }
    {
        int i;
        for(i=0; i<10; i++)
        {
            printIntLine(data[i]);
        }
    }
}
static void func_2()
{
    int * data;
    int dataUninitArray[10];
    data = dataUninitArray;
    ;
    {
        int i;
        for(i=0; i<10; i++)
        {
            data[i] = i;
        }
    }
    {
        int i;
        for(i=0; i<10; i++)
        {
            printIntLine(data[i]);
        }
    }
}
void func_3()
{
    func_1();
    func_2();
}
