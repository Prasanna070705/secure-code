#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    twoIntsStruct * data;
    data = (twoIntsStruct *)malloc(sizeof(twoIntsStruct));
    if (data == NULL) {exit(-1);}
    data->intOne = 5;
    data->intTwo = 6;
    printIntLine(data->intOne);
    printIntLine(data->intTwo);
}
static void func_2()
{
    twoIntsStruct * data;
    ;
    data = (twoIntsStruct *)malloc(sizeof(twoIntsStruct));
    if (data == NULL) {exit(-1);}
    data->intOne = 5;
    data->intTwo = 6;
    printIntLine(data->intOne);
    printIntLine(data->intTwo);
}
void func_3()
{
    func_1();
    func_2();
}
