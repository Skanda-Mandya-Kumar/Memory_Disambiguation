#include "engine.hpp"
#include <stdexcept>
void check(bool x){if(!x)throw std::runtime_error("test failed");}
int main(){for(auto m:{"conservative","aggressive","counter","storeset"}){Engine e(m);e.run({{0,'S',100,4,42,4},{4,'L',100}});check(e.results.at(1)==42);}Engine e("aggressive",3);e.run({{0,'S',100,4,0x11223344},{4,'S',101,1,0xaa},{8,'L',100}});check(e.results.at(2)==0x1122aa44);}
