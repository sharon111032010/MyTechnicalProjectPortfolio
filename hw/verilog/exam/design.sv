// Code your design here
// Code your design here
// Code your design here
// Code your design here
module Comparator(I,O);
  input  [3:0]I;
  output  [3:0]O;
  buf(O[0],O[0]);
  xor(O[1],I[0],I[1]);//
  wire P,Q; //if
  or(P,I[1],I[0]);
  xor(O[2],I[1] | I[0],I[2]);
  or(Q,P,I[2]);
  xor(O[3],Q,I[3]);
endmodule

