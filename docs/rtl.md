# RTL
Run with Icarus Verilog supporting SystemVerilog:
```sh
iverilog -g2012 -s tb -o /tmp/fwd rtl/forward_byte.sv rtl/tb_forward_byte.sv
vvp /tmp/fwd
iverilog -g2012 -s tb -o /tmp/viol rtl/violation_byte.sv rtl/tb_violation.sv
vvp /tmp/viol
```
These are combinational building blocks and a sequential counter, not a full synthesised LSQ. No FPGA timing or resource claims.
