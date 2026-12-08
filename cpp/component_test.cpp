#include "storeset.hpp"
#include "agu.hpp"
#include "store_buffer.hpp"
#include "tlb.hpp"
#include "cache.hpp"
#include <cassert>
int main(){StoreSets s;s.train(4,8);s.observe(8,7);assert(s.dependency(4)==7);assert(effective_address(0,-1)==0xffffffff);Memory m;StoreBuffer b;b.enqueue(0,1,42);assert(b.read(0,m)==42);b.drain(m);assert(m.read(0)==42);TLB t;assert(t.translate(4097,0,{{{0,1},3}})==12289);CacheTiming c(32,1);assert(c.request(0,0)==20);assert(!c.request(64,1));}
