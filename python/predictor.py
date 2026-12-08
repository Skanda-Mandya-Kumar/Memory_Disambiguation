class Predictor:
    def __init__(self,mode):
        if mode not in ("conservative","aggressive","counter","storeset"):raise ValueError("mode")
        self.mode=mode;self.counters={};self.sets={}
    def wait(self,load,unknown):
        if self.mode=="conservative":return bool(unknown)
        if self.mode=="counter":return bool(unknown) and self.counters.get(load.pc,0)>=2
        if self.mode=="storeset":return any(s.pc in self.sets.get(load.pc,set()) for s in unknown)
        return False
    def violation(self,load,store):
        self.counters[load.pc]=min(3,self.counters.get(load.pc,0)+2)
        self.sets.setdefault(load.pc,set()).add(store.pc)
    def success(self,load):
        self.counters[load.pc]=max(0,self.counters.get(load.pc,0)-1)
