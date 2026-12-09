/*Settings
1. Aldec Riviera Pro 2020.04
2. Open EPWave after run if not
*/
`timescale 1ns/1ns
module comparator_1();
  // constants
  
  // general purpose registers
  reg [4:0] P;
  reg [4:0] Q;
   
  // wires
  wire  [6:0] R;
  wire  [6:0] S;
  wire  [5:0] T;
  wire  [4:0] U;
  wire  [4:0] V;
  wire  [9:0] W; 
  wire  [4:0] X;
  wire  Y; 
  wire  Z;

  // assign statements (if any)
  Circuit uut(
    .P(P),
    .Q(Q),
    .R(R),
    .S(S),
    .T(T),
    .U(U),
    .V(V),
    .W(W),
    .X(X),
    .Y(Y),
    .Z(Z)
  );

  initial    
  begin
    
    P=5'b01010; //A=0
    Q=5'b10101;//B=0
  
    #100;   
	P=5'b00011; //A=0
    Q=5'b11100;//B=0
    #100;   
	P=5'b11100; //A=0
  end 
    
  initial 
  begin
    $display("Starting Testbench...");
    #400;
    $finish();
  end

  initial 
  begin
    // Required to dump signals to EPWave
    $dumpfile("dump.vcd");
    $dumpvars(1);
  end
endmodule
