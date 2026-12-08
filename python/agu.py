def effective_address(base,immediate,xlen=32):
    if xlen not in (32,64):raise ValueError("XLEN")
    if not -2048<=immediate<=2047:raise ValueError("signed 12-bit immediate")
    return (base+immediate)&((1<<xlen)-1)
