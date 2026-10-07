#include <stdlib.h>
#include "a.h"

int make_value(void)
{
    int *p = malloc(sizeof(int));
    int v;

    *p = 5;
    v = *p;
    free(p);
    return v;
}
