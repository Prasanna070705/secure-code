#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    char * data;
    data = NULL;
    data = (char *)calloc(20, sizeof(char));
    if (data != NULL)
    {
        strcpy(data, "Initialize");
        printLine(data);
        free(data);
    }
}
void func_2()
{
    func_1();
}
