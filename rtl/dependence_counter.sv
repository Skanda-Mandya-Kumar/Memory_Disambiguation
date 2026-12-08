module dependence_counter(input logic clk,reset,violation,success,output logic wait_unknown);
logic [1:0] state;
assign wait_unknown=state[1];
always_ff @(posedge clk)begin
 if(reset)state<=0;
 else if(violation)state<=state[1]?2'b11:state+2'd2;
 else if(success&&state!=0)state<=state-1'b1;
end
endmodule
