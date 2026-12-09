// Code your testbench here
// or browse Examples
/*Settings
1. Aldec Riviera Pro 2020.04
2. Open EPWave after run if not
*/
`timescale 1ns/1ns
module full();
  // constants
  
  // general purpose registers
  reg A,B,S;
   
  // wires
  wire Y;

  // assign statements (if any)
  full_add1 uut(
    .A(A),
    .B(B),
    .S(S),
    .Y(Y)
  );

  initial    
  begin
    A=1'b0; //A=0
    B=1'b0; //B=0
    S=1'b0;
    #20;
    A=1'b1; //A=0
    B=1'b0;//B=1
    S=1'b0;
    #20;
    A=1'b1; //A=1
    B=1'b0; //B=0
    S=1'b1;
    #20;
    A=1'b0; //A=1
    B=1'b0; //B=0
    S=1'b1;
    #20;
    A=1'b0; //A=1
    B=1'b1; //B=0
    S=1'b1;
  end 
    
  initial 
  begin
    $display("Starting Testbench...");
    #200;
    $finish();
  end

  initial 
  begin
    // Required to dump signals to EPWave
    $dumpfile("dump.vcd");
    $dumpvars(1);
  end
endmodule
