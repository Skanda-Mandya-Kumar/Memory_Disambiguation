import argparse,csv,sys
from engine import Engine
from workloads import independent,dependent,mixed
from reference import execute
def main():
    p=argparse.ArgumentParser();p.add_argument("--count",type=int,default=100);p.add_argument("--width",type=int,default=2);p.add_argument("--capacity",type=int,default=16);a=p.parse_args()
    w=csv.writer(sys.stdout);w.writerow(["trace","policy","cycles","retired","ops_per_cycle","violations","stall_attempts","forwarded"])
    for f in (independent,dependent,mixed):
        t=f(a.count);expected=execute(t)
        for mode in ("conservative","aggressive","counter","storeset"):
            e=Engine(mode,a.width,a.capacity);assert e.run(t)==expected
            s=e.stats;w.writerow([f.__name__,mode,e.cycle,s["retired"],s["retired"]/max(1,e.cycle),s["violations"],s["stalls"],s["forwarded"]])
if __name__=="__main__":main()
