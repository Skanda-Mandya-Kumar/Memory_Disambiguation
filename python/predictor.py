from storeset import StoreSets
class Predictor:
    def __init__(self,mode):
        if mode not in ("conservative","aggressive","counter","storeset"):raise ValueError("mode")
        self.mode=mode;self.counters={};self.sets=StoreSets();self.events=0
    def wait(self,load,unknown):
        if self.mode=="conservative":return bool(unknown)
        if self.mode=="counter":return bool(unknown) and self.counters.get(load.pc,0)>=2
        if self.mode=="storeset":self.sets.rebuild([(i,s.pc) for i,s in enumerate(unknown)]);return self.sets.dependency(load.pc) is not None
        return False
    def violation(self,load,store):
        self.counters[load.pc]=min(3,self.counters.get(load.pc,0)+2)
        self.sets.train(load.pc,store.pc)
    def success(self,load):
        self.counters[load.pc]=max(0,self.counters.get(load.pc,0)-1)
        self.events+=1
        if self.events%4096==0:self.sets.clear()
