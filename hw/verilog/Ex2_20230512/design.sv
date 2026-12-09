// Code your design here
module full_add1(A,B,S,Y);
  input A,B,S;
  output Y;
  wire Sn;
  
  
  assign Sn = ~S;
  and (AS,A,Sn);
  and (BS,B,S);
  or(Y,AS,BS);
endmodule 
