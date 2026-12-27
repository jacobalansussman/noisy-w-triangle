// Symmetry reduction of a three-source three-copy array; no LP required.
#include <cstdio>
#include <algorithm>
#include <vector>
#include <array>
#include <map>
#include <set>
#include <cassert>
#include <cstdint>
using namespace std;
using W=uint32_t;
using T=array<int,3>;
using Perm=array<int,9>;
int edge(int a,int b){
    if(a>b)swap(a,b);
    int k=a/3+b/3-1;
    return 9*k+3*(a%3)+b%3;
}
struct Map{
    W data[3][512]={};
    Map(Perm p){
        for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)if(a/3!=b/3){
            int n=edge(a,b), m=edge(p[a],p[b]);
            for(int j=0;j<512;j++)if(j&(1<<(n%9)))data[n/9][j]|=1u<<m;
        }
    }
    W operator()(W v)const{return data[0][v&511]|data[1][(v>>9)&511]|data[2][v>>18];}
};
int main(){
    vector<T> S;T p={0,1,2};do S.push_back(p);while(next_permutation(p.begin(),p.end()));
    vector<Map> G;
    for(auto a:S)for(auto b:S)for(auto c:S)for(auto d:S){
        Perm phi;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)phi[3*i+j]=3*a[i]+(i==0?b:i==1?c:d)[j];
        G.emplace_back(phi);
    }
    vector<uint8_t> seen(1<<27);
    vector<W> orbits;
    for(W v=0;v<seen.size();v++)if(!seen[v]){
        orbits.push_back(v);
        for(auto &m:G)seen[m(v)]=1;
    }
    printf("%zu full orbits\n",orbits.size());fflush(stdout);
    FILE *out=fopen("arrays.bin","wb");
    for(W v:orbits){
        W row[55];row[0]=v;int l=1;
        for(int pass=0;pass<2;pass++){
            W mask=0;
            for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)if(a/3!=b/3){
                auto live=[&](int i){return i%3!=0||(i/3==2&&pass);};
                if(live(a)&&live(b))mask|=1u<<edge(a,b);
            }
            // canonicalize the marked frame under all its preserving permutations
            // data computed once below, by direct lookup
            static vector<W> canon[2];static vector<pair<int,Map>> reps[2];
            auto &h=canon[pass];auto &r=reps[pass];
            auto index=[](W t){return ((t>>4)&3) | ((t>>5)&12) | ((t>>8)&(63<<4)) | ((t>>11)&(63<<10));};
            if(h.empty()){
                h.resize(1<<16);vector<Map> stab;
                set<W> done;
                W piv=1+(pass?0:((1<<9)|(1<<18)));
                for(auto &m:G){
                    if(m(mask)==mask)stab.push_back(m);
                    if(done.insert(m(piv)).second){
                        auto k=find_if(G.begin(),G.end(),[&](Map &k){return k(m(piv))==piv;});
                        r.push_back({m(piv),*k});
                    }
                }
                assert(r.size()==27);
                for(W sub=mask;;sub=(sub-1)&mask){
                    W best=~0u;
                    for(auto &m:stab)best=min(best,m(sub));
                    h[index(sub)]=best;
                    if(!sub)break;
                }
            }
            for(auto &it:r){
                W y=it.second(v);W label=(y&1)|((y>>8)&2)|((y>>16)&4);
                row[l++]=pass? h[index(y&mask)]|(y&1):0;
                if(!pass){
                    // keep pivot bit labels attached to the complementary array
                    static map<W,W> together;
                    W f=(y&mask)|(y&((1u<<18)|(1u<<9)|1u));
                    auto z=together.find(f);
                    if(z!=together.end())row[l-1]=z->second;
                    else{
                        W low=f;
                        for(auto &m:G)if(m(mask)==mask)low=min(low,m(f));
                        row[l-1]=together[f]=low;
                    }
                }
            }
        }
        fwrite(row,sizeof(W),55,out);
    }
    fclose(out);
}
