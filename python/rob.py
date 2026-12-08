class ROB:
    def __init__(self,capacity=32):
        self.capacity=capacity;self.entries={};self.next=0
    def dispatch(self,deps=()):
        if len(self.entries)>=self.capacity:return None
        tag=self.next;self.next+=1;self.entries[tag]=[tuple(deps),False,None];return tag
    def ready(self,tag):return all(d not in self.entries or self.entries[d][1] for d in self.entries[tag][0])
    def complete(self,tag,value):
        if not self.ready(tag):return False
        self.entries[tag][1:]=[True,value];return True
    def replay(self,tag):
        affected={tag}
        for k,e in self.entries.items():
            if any(d in affected for d in e[0]):affected.add(k)
        for k in affected:
            if k in self.entries:self.entries[k][1:]=[False,None]
        return affected
    def retire(self,width=2):
        out=[]
        for k in list(self.entries)[:width]:
            if not self.entries[k][1]:break
            out.append((k,self.entries.pop(k)[2]))
        return out
