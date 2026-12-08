from operation import Op
def independent(n=100):
    return [o for i in range(n) for o in (Op(0,"S",0,value=i,address_delay=8),Op(4,"L",64))]
def dependent(n=100):
    return [o for i in range(n) for o in (Op(0,"S",0,value=i,address_delay=8),Op(4,"L",0))]
def mixed(n=100):
    return [o for i in range(n) for o in (Op(0,"S",0,value=i,address_delay=8),Op(4,"L",0 if i%4==0 else 64))]
