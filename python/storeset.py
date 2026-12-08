class StoreSets:
    """Bounded direct-mapped SSIT and LFST with conservative set merging."""
    def __init__(self,entries=128,sets=32):
        if min(entries,sets)<1:raise ValueError("geometry")
        self.ss=[None]*entries;self.last=[None]*sets;self.next=0
    def index(self,pc):return (pc>>2)%len(self.ss)
    def lookup(self,pc):return self.ss[self.index(pc)]
    def train(self,l,s):
        a,b=self.lookup(l),self.lookup(s)
        if a is None and b is None:
            a=self.next;self.next=(self.next+1)%len(self.last)
        elif a is None:a=b
        if b is not None and b!=a:
            self.ss=[a if x==b else x for x in self.ss]
            tags=[x for x in (self.last[a],self.last[b]) if x is not None]
            self.last[a]=max(tags,default=None);self.last[b]=None
        self.ss[self.index(l)]=self.ss[self.index(s)]=a
    def rebuild(self,older):
        self.last=[None]*len(self.last)
        for tag,pc in older:
            s=self.lookup(pc)
            if s is not None:self.last[s]=tag
    def dependency(self,pc):
        s=self.lookup(pc)
        return None if s is None else self.last[s]
    def clear(self):
        self.ss=[None]*len(self.ss);self.last=[None]*len(self.last);self.next=0
