from dataclasses import dataclass
@dataclass(frozen=True)
class Op:
    pc:int
    kind:str
    address:int
    size:int=4
    value:int=0
    address_delay:int=0
    data_delay:int=0
    def __post_init__(self):
        if self.kind not in ("L","S") or self.size not in (1,2,4,8) or min(self.address,self.address_delay,self.data_delay,self.pc,self.value)<0 or self.value>=1<<(8*self.size):raise ValueError("invalid operation")
    def data(self):return self.value.to_bytes(self.size,"little")
