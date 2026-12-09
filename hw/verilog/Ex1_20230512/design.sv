// Code your design here
module full_add1(A,B,Ci,Co,S);
  input A,B,Ci;
  output Co,S;
  and(AB,AB,B);
  and(ACi,A,Ci);
  and(BCi,B,Ci);
  or(Co,AB,ACi,BCi);
  xor(S,A,B,Ci);
endmodule 
