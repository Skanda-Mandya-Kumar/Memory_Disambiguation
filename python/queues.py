class Queue:
    def __init__(self,capacity):
        if capacity<1:raise ValueError("capacity")
        self.capacity=capacity;self.entries={}
    def allocate(self,tag,entry):
        if tag in self.entries or len(self.entries)>=self.capacity:return False
        self.entries[tag]=entry;return True
    def older(self,tag):return [(k,self.entries[k]) for k in sorted(self.entries) if k<tag]
    def remove(self,tag):return self.entries.pop(tag)
    def squash(self,tag):
        for k in list(self.entries):
            if k>tag:del self.entries[k]
class LoadQueue(Queue):pass
class StoreQueue(Queue):pass
