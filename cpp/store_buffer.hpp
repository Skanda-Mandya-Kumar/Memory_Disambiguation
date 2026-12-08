#pragma once
#include "memory.hpp"
#include <deque>
#include <vector>
#include <stdexcept>
class StoreBuffer{
 struct Entry{std::uint64_t a,v;unsigned n;};std::deque<Entry> q;unsigned cap;
public: explicit StoreBuffer(unsigned c=8):cap(c){if(!c)throw std::invalid_argument("capacity");}
 bool enqueue(std::uint64_t a,unsigned n,std::uint64_t v){if(!n||n>8)throw std::invalid_argument("size");if(q.size()==cap)return false;q.push_back({a,v,n});return true;}
 unsigned char read(std::uint64_t a,const Memory& m)const{for(auto i=q.rbegin();i!=q.rend();++i)if(a>=i->a&&a-i->a<i->n)return (i->v>>(8*(a-i->a)))&255;return m.read(a);}
 bool drain(Memory& m){if(q.empty())return false;auto e=q.front();q.pop_front();m.write(e.a,e.n,e.v);return true;}
};
