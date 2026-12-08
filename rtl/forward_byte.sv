module forward_byte #(parameter N=8)(input logic [31:0] load_addr,input logic [N-1:0] older,addr_valid,data_valid,input logic [N-1:0][31:0] store_addr,input logic [N-1:0][7:0] store_byte,input logic [7:0] memory_byte,output logic [7:0] result,output logic stall,forwarded);
always_comb begin
 result=memory_byte;stall=0;forwarded=0;
 for(int i=0;i<N;i++)if(older[i]&&addr_valid[i]&&store_addr[i]==load_addr)begin
 stall=!data_valid[i];forwarded=data_valid[i];result=store_byte[i];
 end
end
endmodule
