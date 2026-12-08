#pragma once
#include <map>
#include <list>
#include <optional>
#include <cstdint>
#include <stdexcept>
class CacheTiming{
 unsigned lines,mshrs,hit,miss;std::list<std::uint64_t> cache;std::map<std::uint64_t,unsigned> pending;
public: CacheTiming(unsigned l=32,unsigned m=4,unsigned h=1,unsigned d=20):lines(l),mshrs(m),hit(h),miss(d){if(!l||!m||!h||!d)throw std::invalid_argument("geometry");}
 void tick(unsigned c){for(auto i=pending.begin();i!=pending.end();){if(i->second<=c){cache.remove(i->first);cache.push_back(i->first);if(cache.size()>lines)cache.pop_front();i=pending.erase(i);}else ++i;}}
 std::optional<unsigned> request(std::uint64_t a,unsigned c){tick(c);auto l=a/64;for(auto x:cache)if(x==l){cache.remove(l);cache.push_back(l);return c+hit;}if(pending.count(l))return pending[l];if(pending.size()>=mshrs)return {};return pending[l]=c+miss;}
};
