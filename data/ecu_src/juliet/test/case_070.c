#include "../std_testcase.h"
#define DEST_SIZE 10
static int staticFive = 5;
void func_1()
{
    if(staticFive==5)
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
