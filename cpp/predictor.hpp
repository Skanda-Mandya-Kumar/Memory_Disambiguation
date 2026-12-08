#pragma once
#include "operation.hpp"
#include "storeset.hpp"
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <algorithm>
#include <string>
#include <stdexcept>
class Predictor{
 std::string mode;std::unordered_map<unsigned,unsigned> counters;StoreSets sets;unsigned events=0;
public: explicit Predictor(std::string m):mode(m){if(m!="conservative"&&m!="aggressive"&&m!="counter"&&m!="storeset")throw std::invalid_argument("mode");}
bool wait(const Op& l,const std::vector<Op>& unknown){if(mode=="conservative")return !unknown.empty();if(mode=="counter")return !unknown.empty()&&counters[l.pc]>=2;if(mode=="storeset"){sets.begin();for(unsigned i=0;i<unknown.size();++i)sets.observe(unknown[i].pc,i);return sets.dependency(l.pc)>=0;}return false;}
void violation(const Op& l,const Op& s){counters[l.pc]=std::min(3u,counters[l.pc]+2);sets.train(l.pc,s.pc);}
void success(const Op& l){if(counters[l.pc])--counters[l.pc];if(++events%4096==0)sets.clear();}
};
