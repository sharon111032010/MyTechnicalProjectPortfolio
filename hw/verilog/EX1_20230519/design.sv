// Code your design here
module Comparator(A, B, C, X, Y, Z);
  input [3:0] A;
  input [3:0] B;
  input [3:0] C;
  output [3:0] X;
  output [3:0] Y;
  output [3:0] Z;
  assign X=(A >B) ? ((A >C) ? A : C) : ((B >C) ? B : C);
  assign Y=(A <B) ? ((A <C) ? A : C) : ((B <C) ? B : C);
  assign Z=(A > B) ? ((A < C) ? A : ((B > C) ? B : C)) : ((A > C) ? A : ((B < C) ? B : C));
  
endmodule

