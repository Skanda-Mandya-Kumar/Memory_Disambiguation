#pragma once
#include <map>
#include <vector>
#include <set>
#include <optional>
#include <cstdint>
class ROB{
 struct Entry{std::vector<unsigned> deps;std::optional<std::uint64_t> value;};std::map<unsigned,Entry> q;unsigned next=0,cap;
public:explicit ROB(unsigned c=32):cap(c){}
 std::optional<unsigned> dispatch(std::vector<unsigned> deps={}){if(q.size()>=cap)return {};unsigned t=next++;q.emplace(t,Entry{deps,{}});return t;}
 bool complete(unsigned t,std::uint64_t v){auto &e=q.at(t);for(auto d:e.deps)if(q.count(d)&&!q.at(d).value)return false;e.value=v;return true;}
 std::set<unsigned> replay(unsigned t){std::set<unsigned> a{t};for(auto &p:q)for(auto d:p.second.deps)if(a.count(d))a.insert(p.first);for(auto k:a)if(q.count(k))q.at(k).value.reset();return a;}
 unsigned retire(unsigned w=2){unsigned n=0;while(n<w&&!q.empty()&&q.begin()->second.value){q.erase(q.begin());++n;}return n;}
};
