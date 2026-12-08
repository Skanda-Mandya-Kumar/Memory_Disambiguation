from collections import deque
class StoreBuffer:
    def __init__(self,capacity=8):
        if capacity<1:raise ValueError("capacity")
        self.capacity=capacity;self.q=deque()
    def enqueue(self,address,data):
        if len(self.q)==self.capacity:return False
        self.q.append((address,bytes(data)));return True
    def read(self,address,size,memory):
        out=bytearray(memory.read(address,size))
        for a,data in self.q:
            for i,b in enumerate(data):
                if address<=a+i<address+size:out[a+i-address]=b
        return bytes(out)
    def drain(self,memory):
        if self.q:
            a,d=self.q.popleft();memory.write(a,d);return True
        return False
