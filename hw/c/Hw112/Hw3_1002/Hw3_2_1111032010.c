#include <stdio.h>
#include <stdlib.h>
int  main (void){
    printf("int size is %lu\n",sizeof( unsigned int));
    printf("long size is %lu\n",sizeof(unsigned long int));
    printf("short size is %lu\n",sizeof( unsigned short int ));
    printf("float size is %lu\n",sizeof(float));
    printf("double size is %lu\n",sizeof(double));
    system("pause");
    return 0 ;
}
