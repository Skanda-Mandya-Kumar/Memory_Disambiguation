from operation import Op
from engine import Engine
trace=[op for i in range(30) for op in (Op(0,"S",100,value=i,address_delay=5),Op(4,"L",100),Op(8,"L",200))]
for mode in ("conservative","aggressive","counter","storeset"):
    e=Engine(mode);e.run(trace);print(mode,e.cycle,e.stats)
