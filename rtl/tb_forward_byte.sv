module tb;
logic [31:0] a;logic [1:0] older,av,dv;logic [1:0][31:0] sa;logic [1:0][7:0] sd;logic [7:0] result;logic stall,fwd;
forward_byte #(.N(2)) dut(a,older,av,dv,sa,sd,8'd0,result,stall,fwd);
initial begin a=4;older=3;av=3;dv=3;sa[0]=4;sa[1]=4;sd[0]=1;sd[1]=2;#1;if(result!=2||stall||!fwd)$fatal;dv=1;#1;if(!stall)$fatal;$finish;end
endmodule
