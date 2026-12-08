#pragma once
#include <vector>
#include <algorithm>
#include <stdexcept>
class StoreSets{
 std::vector<int> ss,last;unsigned next=0;
 unsigned index(unsigned pc)const{return (pc>>2)%ss.size();}
public:
 StoreSets(unsigned entries=128,unsigned sets=32):ss(entries,-1),last(sets,-1){if(!entries||!sets)throw std::invalid_argument("geometry");}
 int lookup(unsigned pc)const{return ss[index(pc)];}
 void train(unsigned l,unsigned s){int a=lookup(l),b=lookup(s);if(a<0&&b<0){a=next;next=(next+1)%last.size();}else if(a<0)a=b;if(b>=0&&b!=a){for(auto &x:ss)if(x==b)x=a;last[a]=std::max(last[a],last[b]);last[b]=-1;}ss[index(l)]=ss[index(s)]=a;}
 void begin(){std::fill(last.begin(),last.end(),-1);}
 void observe(unsigned pc,int tag){int s=lookup(pc);if(s>=0)last[s]=tag;}
 int dependency(unsigned pc)const{int s=lookup(pc);return s<0?-1:last[s];}
 void clear(){std::fill(ss.begin(),ss.end(),-1);begin();next=0;}
};
