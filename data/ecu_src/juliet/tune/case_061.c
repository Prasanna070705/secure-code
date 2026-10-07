#include "../std_testcase.h"
#define DEST_SIZE 10
void func_1()
{
    int j;
    for(j = 0; j < 1; j++)
    {
        {
            char dest[DEST_SIZE];
            char *result;
            result = gets(dest);
            if (result == NULL)
            {
                printLine("Error Condition: alter control flow to indicate action taken");
                exit(1);
            }
            dest[DEST_SIZE-1] = '\0';
            printLine(dest);
        }
    }
}
