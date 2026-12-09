// Code your design here
// Code your design here
// Code your design here
module Comparator(I1, I0, O3, O2, O1,O0);
  input  I1;
  input  I0;
  output  O3;
  output  O2;
  output  O1;
  output  O0;
  reg  O3;
  reg  O2;
  reg  O1;
  reg  O0;
  always@(I1 or I0)
    if ({I1, I0}==2'b00){
      O3,
      O2,
      O1,
      O0
    }=4'b0000;
  else if ({I1, I0}==2'b01){
      O3,
      O2,
      O1,
      O0
  }=4'b0001;
  else if ({I1, I0}==2'b10){
      O3,
      O2,
      O1,
      O0
  }=4'b0100;
  
  else if ({I1, I0}==2'b11){
      O3,
      O2,
      O1,
      O0
  }=4'b1001;
endmodule

