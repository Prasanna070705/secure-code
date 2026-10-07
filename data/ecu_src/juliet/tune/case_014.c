#include "../std_testcase.h"
#include <wchar.h>
#ifdef _WIN32
#define SNPRINTF _snwprintf
#else
#define SNPRINTF swprintf
#endif
static void func_1()
{
    wchar_t * data;
    wchar_t func_2[50];
    wchar_t func_3[100];
    data = func_3;
    data[0] = L'\0';
    {
        wchar_t source[100];
        wmemset(source, L'C', 100-1);
        source[100-1] = L'\0';
        SNPRINTF(data, 100, L"%s", source);
        printWLine(data);
    }
}
void func_4()
{
    func_1();
}
