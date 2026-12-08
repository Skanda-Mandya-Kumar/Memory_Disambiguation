from memory import Memory
def execute(trace):
    m=Memory();out={}
    for i,op in enumerate(trace):
        if op.kind=="S":m.write(op.address,op.data())
        else:out[i]=int.from_bytes(m.read(op.address,op.size),"little")
    return out
