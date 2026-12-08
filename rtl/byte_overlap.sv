module byte_overlap(input logic [31:0] a,b,input logic [3:0] size_a,size_b,output logic overlap);
logic [32:0] end_a,end_b;
always_comb begin
 end_a={1'b0,a}+size_a;end_b={1'b0,b}+size_b;
 overlap=(size_a!=0)&&(size_b!=0)&&({1'b0,a}<end_b)&&({1'b0,b}<end_a);
end
endmodule
