#pragma once
#include "operation.hpp"
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <algorithm>
#include <string>
#include <stdexcept>
class Predictor{
 std::string mode;std::unordered_map<unsigned,unsigned> counters;std::unordered_map<unsigned,std::unordered_set<unsigned>> sets;
public: explicit Predictor(std::string m):mode(m){if(m!="conservative"&&m!="aggressive"&&m!="counter"&&m!="storeset")throw std::invalid_argument("mode");}
bool wait(const Op& l,const std::vector<Op>& unknown){if(mode=="conservative")return !unknown.empty();if(mode=="counter")return !unknown.empty()&&counters[l.pc]>=2;if(mode=="storeset")for(auto s:unknown)if(sets[l.pc].count(s.pc))return true;return false;}
void violation(const Op& l,const Op& s){counters[l.pc]=std::min(3u,counters[l.pc]+2);sets[l.pc].insert(s.pc);}
void success(const Op& l){if(counters[l.pc])--counters[l.pc];}
};
