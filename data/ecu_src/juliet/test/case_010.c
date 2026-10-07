#include "../std_testcase.h"
void func_1()
{
    FILE * data;
    data = NULL;
    data = fopen("file.txt", "w+");
    fclose(data);
}
