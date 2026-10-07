#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    twoIntsStruct * data;
    data = NULL;
    data = (twoIntsStruct *)calloc(1, sizeof(twoIntsStruct));
    if (data != NULL)
    {
        data[0].intOne = 1;
        data[0].intTwo = 1;
        printStructLine(&data[0]);
        free(data);
    }
}
void func_2()
{
    func_1();
}
