#pragma once
#include <map>
#include <list>
#include <cstdint>
#include <stdexcept>
class TLB{
 using Key=std::pair<unsigned,std::uint64_t>;std::list<Key> order;std::map<Key,std::uint64_t> entries;unsigned cap;
public: unsigned hits=0,misses=0;explicit TLB(unsigned c=16):cap(c){if(!c)throw std::invalid_argument("capacity");}
 std::uint64_t translate(std::uint64_t va,unsigned asid,const std::map<Key,std::uint64_t>& pt){Key k={asid,va>>12};if(entries.count(k)){++hits;order.remove(k);}else{++misses;entries[k]=pt.at(k);if(entries.size()>cap){entries.erase(order.front());order.pop_front();}}order.push_back(k);return (entries.at(k)<<12)|(va&4095);}
 void flush(){entries.clear();order.clear();}
};
