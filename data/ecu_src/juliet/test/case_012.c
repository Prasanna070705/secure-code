#include "../std_testcase.h"
void func_1()
{
    {
        int *intPointer = NULL;
        if (intPointer == NULL)
        {
            printIntLine(*intPointer);
        }
    }
}
