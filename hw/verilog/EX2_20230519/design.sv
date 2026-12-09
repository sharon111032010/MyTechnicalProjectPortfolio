module Circuit(P,Q,R,S,T,U,V,W,X,Y,Z);
  input [4:0] P;
  input [4:0] Q;
  output reg [6:0] R;
  output reg [6:0] S;
  output reg [5:0] T;
  output reg [4:0] U;
  output reg [4:0] V;
  output reg [9:0] W; 
  output reg [4:0] X;
  output reg Y;
  output reg Z;

  // a. R = P * 3
  assign R = P * 3;

  // b. S = Q / 2 (right shift)
  assign S = Q >> 1;

  // c. T = Units digit of student ID + P
  assign T = (P[0] + P[1] + P[2] + P[3] + P[4]) + P;

  // d. U = bitwise NOT (P and Q)
  assign U = ~(P & Q);

  // e. V = P circular right shift
  assign V = {P[0], P[4:1]};

  // f. W = Middle bits of concatenation of P and Q
  assign W = {P[3:1], Q[3:1]};

  // g. x = If P > 10, take P. If P <= 10, take Q
  assign X = (P > 10) ? P : Q;

  // h. If Q is between 10 (inclusive) and 20 (inclusive), Y = 1. Otherwise, Y = 0
  assign Y = (Q >= 10 && Q <= 20) ? 1 : 0;

  // i. If the total count of '1's in the inputs is odd, Z = 1. Otherwise, Z = 0
  assign Z = (P[0] ^ P[1] ^ P[2] ^ P[3] ^ P[4] ^ Q[0] ^ Q[1] ^ Q[2] ^ Q[3] ^ Q[4]) ? 1 : 0;

endmodule

