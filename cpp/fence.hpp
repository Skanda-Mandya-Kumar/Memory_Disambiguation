#pragma once
#include <vector>
inline bool can_issue(unsigned tag,const std::vector<unsigned>& fences){for(auto f:fences)if(f<tag)return false;return true;}
inline bool can_retire_fence(unsigned tag,const std::vector<unsigned>& memory,bool empty){if(!empty)return false;for(auto m:memory)if(m<tag)return false;return true;}
