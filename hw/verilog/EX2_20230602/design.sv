// Code your design here
// Code your design here
// Code your design here
module Comparator(I2,I1, I0, O2, O1,O0);
  input  I2;
  input  I1;
  input  I0;
  output  O2;
  output  O1;
  output  O0;
  reg  O2;
  reg  O1;
  reg  O0;
  always@(I1 or I0 or I2)
    if ({I2,I1, I0}==3'b000){
      O2,
      O1,
      O0
    }=3'b011;
  else if ({I2,I1,I0}==3'b001){
      O2,
      O1,
      O0
  }=3'b100;
  else if ({I2,I1,I0}==3'b010){
      O2,
      O1,
      O0
  }=3'b101;
  
  else if ({I2,I1,I0}==3'b011){
      O2,
      O1,
      O0
  }=3'b110;
  else if ({I2,I1,I0}==3'b100){
      O2,
      O1,
      O0
  }=3'b111;
  else if ({I2,I1,I0}==3'b101){
      O2,
      O1,
      O0
  }=3'b000;
  else if ({I2,I1,I0}==3'b110){
      O2,
      O1,
      O0
  }=3'b001;
  else if ({I2,I1,I0}==3'b111){
      O2,
      O1,
      O0
  }=3'b010;
endmodule

