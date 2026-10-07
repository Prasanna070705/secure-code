#include "../std_testcase.h"
#include <wchar.h>
static void func_1()
{
    char * data;
    data = NULL;
    data = (char *)ALLOCA(100*sizeof(char));
    strcpy(data, "A String");
    printLine(data);
    ;
}
static void func_2()
{
    char * data;
    data = NULL;
    data = (char *)calloc(100, sizeof(char));
    if (data == NULL) {exit(-1);}
    strcpy(data, "A String");
    printLine(data);
    free(data);
}
void func_3()
{
    func_1();
    func_2();
}
