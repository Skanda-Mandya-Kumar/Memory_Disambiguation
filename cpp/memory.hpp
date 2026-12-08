#pragma once
#include <unordered_map>
#include <cstdint>
class Memory{std::unordered_map<std::uint64_t,unsigned char> bytes;
public: unsigned char read(std::uint64_t a)const{auto i=bytes.find(a);return i==bytes.end()?0:i->second;}
void write(std::uint64_t a,unsigned n,std::uint64_t v){for(unsigned i=0;i<n;++i)bytes[a+i]=(v>>(8*i))&255;}
};
