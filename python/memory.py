class Memory:
    def __init__(self): self.bytes={}
    def read(self,address,size):
        return bytes(self.bytes.get(address+i,0) for i in range(size))
    def write(self,address,data):
        for i,b in enumerate(data): self.bytes[address+i]=b
