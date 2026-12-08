module violation_byte(input logic store_resolved,load_executed,overlap,input logic [31:0] store_age,load_age,source_age,input logic source_valid,output logic violation);
assign violation=store_resolved&&load_executed&&overlap&&(store_age<load_age)&&(!source_valid||source_age<store_age);
endmodule
