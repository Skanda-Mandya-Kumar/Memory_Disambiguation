from memory import Memory
from predictor import Predictor
from forwarding import read_bytes,overlap
class Engine:
    def __init__(self,mode="storeset",width=2,capacity=16):
        if min(width,capacity)<1:raise ValueError("geometry")
        self.predictor=Predictor(mode);self.width=width;self.capacity=capacity
        self.memory=Memory();self.cycle=0;self.stats=dict(retired=0,violations=0,stalls=0,forwarded=0,loads=0);self.results={}
    def run(self,trace):
        q=[];next_id=0
        while q or next_id<len(trace):
            self.cycle+=1
            for _ in range(self.width):
                if len(q)>=self.capacity or next_id>=len(trace):break
                q.append(dict(tag=next_id,op=trace[next_id],born=self.cycle,result=None,sources=(),violated=False));next_id+=1
            # Validate newly resolved stores against previously executed younger loads.
            for j,e in enumerate(q):
                s=e["op"]
                if s.kind!="S" or self.cycle!=e["born"]+s.address_delay:continue
                for k in range(j+1,len(q)):
                    l=q[k];op=l["op"]
                    if op.kind!="L" or l["result"] is None:continue
                    if any(s.address<=op.address+i<s.address+s.size and src<e["tag"] for i,src in enumerate(l["sources"])):
                        self.stats["violations"]+=1;self.predictor.violation(op,s);l["violated"]=True
                        l["result"]=None;l["sources"]=()
            issued=0
            for j,e in enumerate(q):
                op=e["op"]
                if op.kind!="L" or e["result"] is not None or self.cycle<e["born"]+op.address_delay:continue
                if issued>=self.width:break
                older=[(s["tag"],s["op"],s["born"]) for s in q[:j] if s["op"].kind=="S"]
                unknown=[s for _,s,b in older if self.cycle<b+s.address_delay]
                if self.predictor.wait(op,unknown):self.stats["stalls"]+=1;continue
                data,src=read_bytes(op,older,self.memory,self.cycle)
                if data is None:self.stats["stalls"]+=1;continue
                e["result"]=data;e["sources"]=src;issued+=1
            for _ in range(self.width):
                if not q:break
                e=q[0];op=e["op"]
                if op.kind=="S":
                    if self.cycle<e["born"]+max(op.address_delay,op.data_delay):break
                    self.memory.write(op.address,op.data())
                else:
                    if e["result"] is None:break
                    self.results[e["tag"]]=int.from_bytes(e["result"],"little")
                    self.stats["loads"]+=1;self.stats["forwarded"]+=any(x>=0 for x in e["sources"])
                    if not e["violated"]:self.predictor.success(op)
                q.pop(0);self.stats["retired"]+=1
        return self.results
