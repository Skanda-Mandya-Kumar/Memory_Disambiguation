#include "engine.hpp"
#include <iostream>
int main(){std::vector<Op> t;for(unsigned i=0;i<30;++i){t.push_back({0,'S',100,4,i,5,0});t.push_back({4,'L',100});t.push_back({8,'L',200});}for(auto m:{"conservative","aggressive","counter","storeset"}){Engine e(m);e.run(t);std::cout<<m<<","<<e.cycle<<","<<e.violations<<","<<e.stalls<<","<<e.forwarded<<"\n";}}
