from collections import OrderedDict
class CacheTiming:
    def __init__(self,lines=32,line_size=64,mshrs=4,hit=1,miss=20):
        if min(lines,line_size,mshrs,hit,miss)<1:raise ValueError("geometry")
        self.lines=lines;self.line_size=line_size;self.mshrs=mshrs;self.hit=hit;self.miss=miss;self.cache=OrderedDict();self.pending={}
    def tick(self,cycle):
        for line,end in sorted(self.pending.items(),key=lambda x:x[1]):
            if end<=cycle:
                del self.pending[line];self.cache[line]=None;self.cache.move_to_end(line)
                if len(self.cache)>self.lines:self.cache.popitem(last=False)
    def request(self,address,cycle):
        self.tick(cycle);line=address//self.line_size
        if line in self.cache:self.cache.move_to_end(line);return cycle+self.hit
        if line in self.pending:return self.pending[line]
        if len(self.pending)>=self.mshrs:return None
        self.pending[line]=cycle+self.miss;return self.pending[line]
