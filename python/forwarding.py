def overlap(a,n,b,m):return a<b+m and b<a+n

def read_bytes(load,stores,memory,cycle):
    result=bytearray(memory.read(load.address,load.size)); sources=[]
    for i in range(load.size):
        a=load.address+i
        for tag,s,born in reversed(stores):
            if cycle<born+s.address_delay:continue
            if s.address<=a<s.address+s.size:
                if cycle<born+s.data_delay:return None,()
                result[i]=s.data()[a-s.address];sources.append(tag);break
        else:sources.append(-1)
    return bytes(result),tuple(sources)
