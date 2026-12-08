#pragma once
#include "memory.hpp"
#include "predictor.hpp"
#include <deque>
#include <optional>
#include <map>
#include <array>
class Engine{
 struct Entry{unsigned tag,born;Op op;std::optional<std::uint64_t> result;std::array<int,8> sources{};bool violated=false;};
 unsigned width,capacity;Predictor predictor;Memory memory;
public:
 unsigned cycle=0,retired=0,violations=0,stalls=0,forwarded=0,loads=0;
 std::map<unsigned,std::uint64_t> results;
 Engine(std::string mode="storeset",unsigned w=2,unsigned c=16):width(w),capacity(c),predictor(mode){if(!w||!c)throw std::invalid_argument("geometry");}
 void run(const std::vector<Op>& trace){
 for(auto o:trace)if((o.kind!='L'&&o.kind!='S')||(o.size!=1&&o.size!=2&&o.size!=4&&o.size!=8))throw std::invalid_argument("operation");
 std::deque<Entry> q;unsigned next=0;
 while(!q.empty()||next<trace.size()){
 ++cycle;
 for(unsigned i=0;i<width&&q.size()<capacity&&next<trace.size();++i){q.push_back({next,cycle,trace[next],{}});++next;}
 for(unsigned j=0;j<q.size();++j){auto &s=q[j];if(s.op.kind!='S'||cycle!=s.born+s.op.address_delay)continue;
 for(unsigned k=j+1;k<q.size();++k){auto &l=q[k];if(l.op.kind!='L'||!l.result)continue;
 bool bad=false;for(unsigned b=0;b<l.op.size;++b){auto a=l.op.address+b;if(a>=s.op.address&&a-s.op.address<s.op.size&&l.sources[b]<int(s.tag))bad=true;}
 if(bad){++violations;predictor.violation(l.op,s.op);l.violated=true;l.result.reset();}}}
 unsigned issued=0;
 for(unsigned j=0;j<q.size()&&issued<width;++j){auto &l=q[j];if(l.op.kind!='L'||l.result||cycle<l.born+l.op.address_delay)continue;
 std::vector<Op> unknown;for(unsigned k=0;k<j;++k)if(q[k].op.kind=='S'&&cycle<q[k].born+q[k].op.address_delay)unknown.push_back(q[k].op);
 if(predictor.wait(l.op,unknown)){++stalls;continue;}
 bool ready=true;std::uint64_t value=0;
 for(unsigned b=0;b<l.op.size;++b){auto a=l.op.address+b;unsigned byte=memory.read(a);l.sources[b]=-1;
 for(unsigned k=j;k>0;--k){auto &s=q[k-1];if(s.op.kind!='S'||cycle<s.born+s.op.address_delay||a<s.op.address||a-s.op.address>=s.op.size)continue;
 if(cycle<s.born+s.op.data_delay){ready=false;break;}
 byte=(s.op.value>>(8*(a-s.op.address)))&255;l.sources[b]=s.tag;break;}
 value|=std::uint64_t(byte)<<(8*b);}
 if(!ready){++stalls;continue;}l.result=value;++issued;}
 for(unsigned i=0;i<width&&!q.empty();++i){auto &e=q.front();auto o=e.op;
 if(o.kind=='S'){if(cycle<e.born+std::max(o.address_delay,o.data_delay))break;memory.write(o.address,o.size,o.value);}
 else{if(!e.result)break;results[e.tag]=*e.result;++loads;bool f=false;for(unsigned b=0;b<o.size;++b)f|=e.sources[b]>=0;forwarded+=f;if(!e.violated)predictor.success(o);}
 q.pop_front();++retired;}
 }}
};
