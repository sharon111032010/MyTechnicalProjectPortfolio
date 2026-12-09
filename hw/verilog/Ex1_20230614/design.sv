module Comparator(D,Q);
  input  [3:0]D;
  output  [7:0]Q;
  reg [7:0]Q;
  always@(D)
  	begin
   	case (D)
      0 : Q = 1;
      1 : Q = 7'b1001111;
      2 : Q = 7'b0010010;
      3 : Q = 7'b0010010;
      4 : Q = 7'b0000110;
      5 : Q = 7'b1001100;
      6 : Q = 7'b0100100;
      7 : Q = 7'b0100000;
      8 : Q = 7'b0001101;
      9 : Q = 7'b0000000;
      10 : Q = 7'b0000100;
      11 : Q = 7'b0001000;
      12 : Q = 7'b1100000;
      13 : Q = 7'b0110001;
      14 : Q = 7'b1000010;
      15 : Q = 7'b0110000;
      16 : Q = 7'b0111000;
      default ;
    endcase
   end
endmodule

