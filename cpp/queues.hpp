#pragma once
#include <map>
#include <vector>
template<class T> class AgeQueue{
 std::map<unsigned,T> q;unsigned cap;
public:explicit AgeQueue(unsigned c):cap(c){}
 bool allocate(unsigned tag,T entry){return q.size()<cap&&q.emplace(tag,entry).second;}
 std::vector<T> older(unsigned tag)const{std::vector<T> r;for(auto &p:q){if(p.first>=tag)break;r.push_back(p.second);}return r;}
 void remove(unsigned tag){q.erase(tag);}
 void squash(unsigned tag){q.erase(q.upper_bound(tag),q.end());}
};
