from collections import OrderedDict
class TLB:
    def __init__(self,capacity=16,page_bits=12):
        if capacity<1 or page_bits<1:raise ValueError("geometry")
        self.capacity=capacity;self.bits=page_bits;self.entries=OrderedDict();self.hits=0;self.misses=0
    def translate(self,va,asid,page_table):
        vpn=va>>self.bits;k=(asid,vpn)
        if k in self.entries:self.hits+=1;self.entries.move_to_end(k)
        else:
            self.misses+=1
            if k not in page_table:raise KeyError("page fault")
            self.entries[k]=page_table[k]
            if len(self.entries)>self.capacity:self.entries.popitem(last=False)
        return (self.entries[k]<<self.bits)|(va&((1<<self.bits)-1))
    def flush(self):self.entries.clear()
