module tb;
logic sr,le,ov,sv,v;logic [31:0] sa,la,src;
violation_byte dut(sr,le,ov,sa,la,src,sv,v);
initial begin sr=1;le=1;ov=1;sa=3;la=8;src=1;sv=1;#1;if(!v)$fatal;src=5;#1;if(v)$fatal;sv=0;#1;if(!v)$fatal;$finish;end
endmodule
