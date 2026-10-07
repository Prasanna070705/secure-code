#include "../std_testcase.h"
#include <wchar.h>
void func_1()
{
    char * data;
    data = NULL;
    data = (char *)calloc(20, sizeof(char));
    strcpy(data, "Initialize");
    printLine(data);
    free(data);
}
