// Code your testbench here
// or browse Examples
// Code your testbench here
// or browse Examples
// Code your testbench here
// or browse Examples
// Code your testbench here
// or browse Examples
/*Settings
1. Aldec Riviera Pro 2020.04
2. Open EPWave after run if not
*/
`timescale 1ns/1ns
module nand_test();
  // constants
  
  // general purpose registers
  reg [3:0]S;
  reg [4:0]A;
  reg [4:0]B;
  
   
  // wires
  wire [4:0]Alu;

  // assign statements (if any)
  Comparator uut(
    .S(S),
    .A(A),
    .B(B),
    .Alu(Alu)
  );

  initial    
  begin
    S=4'b1101;
    A=5'b10101; //A=0
    B=5'b01100; //B=0
    #20;
    S=4'b1100;
    A=5'b10101; //A=0
    B=5'b01100; //B=0
    #20;
    S=4'b0111;
    A=5'b10101; //A=0
    B=5'b01100; //B=0
    #20
    S=4'b0101;
    A=5'b10101; //A=0
    B=5'b01100; //B=0
    #20
    S=4'b0001;
    A=5'b10101; //A=0
    B=5'b01100; //B=0
    #20
    S=4'b0000;
    A=5'b10101; //A=0
    B=5'b01100; //B=0
    #20
    S=4'b1111;
    A=5'b10101; //A=0
    B=5'b01100; //B=0
  end 
    
  initial 
  begin
    $display("Starting Testbench...");
    #500;
    $finish();
  end

  initial 
  begin
    // Required to dump signals to EPWave
    $dumpfile("dump.vcd");
    $dumpvars(0);
  end
endmodule
