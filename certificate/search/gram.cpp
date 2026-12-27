#include <cstdint>
#include <algorithm>
#include <cmath>
using namespace std;
extern "C" void gram(const int n,const int m,const int *ptr,const int *id,const double *a,const double *x,double* out){
 // input in CSC, compute lower triangle only
 for(int k=0;k<n;k++){
     if(x[k]<1e-22)continue;
     int end=ptr[k+1];
     for(int j=ptr[k];j<end;j++){
         double factor=a[j]*x[k];double *dst=out+id[j]*m;
         for(int i=ptr[k];i<=j;i++)
             dst[id[i]]+=a[i]*factor;
     }
 }
}
