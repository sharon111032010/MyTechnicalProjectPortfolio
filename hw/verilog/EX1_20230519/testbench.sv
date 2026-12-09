/*Settings
1. Aldec Riviera Pro 2020.04
2. Open EPWave after run if not
*/
`timescale 1ns/1ns
module comparator_1();
  // constants
  
  // general purpose registers
  reg [3:0]A;
  reg [3:0]B;
  reg [3:0]C;
   
  // wires
  wire [3:0]X;
  wire [3:0]Y;
  wire [3:0]Z;

  // assign statements (if any)
  Comparator uut(
    .A(A),
    .B(B),
    .C(C),
    .X(X),
    .Y(Y),
    .Z(Z)
  );

  initial    
  begin
    A=4'b1111; //A=0
    B=4'b1010;//B=0
    C=4'b0000;    
    #100;   
    A=4'b1011; //A=0
    B=4'b1000;//B=0
    C=4'b0001;
    #100;
    
    A=4'b0101; //A=0
    C=4'b1010;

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
    $dumpvars(1);
  end
endmodule
