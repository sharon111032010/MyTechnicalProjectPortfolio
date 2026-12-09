// Code your design here
// Code your design here
// Code your design here
// Code your design here
// Code your design here
module Comparator(S,A,B,Alu);
  input [3:0] S;
  input [4:0] A;
  input [4:0] B;
  output [4:0] Alu;
  reg [4:0] Alu;
  
  
  always@(S or A or B)
  	begin
    case (S)
      4'b1101 : Alu = ~(A&B);
      4'b1100 : Alu = ~(A^B);
      4'b0111 : Alu = A>>1;
      4'b0101 : Alu = B<<1;
      4'b0001 : Alu = (A > B) ? A:B;
      4'b0000 : Alu =(A > B) ? 5'b11111 :5'b00000;
      default : Alu = 0;
    endcase
   end
endmodule

