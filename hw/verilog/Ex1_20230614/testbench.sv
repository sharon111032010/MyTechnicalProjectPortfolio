// Code your testbench here
// or browse Examples


`timescale 1ns/1ns
module nand_test();
  // constants
  
  // general purpose registers
  reg [3:0]D;
  wire [7:0]Q;

  // assign statements (if any)
  Comparator uut(
    .D(D),
    .Q(Q)
  );

  initial    
  begin
    D=4'b0000;
    #10
    D=4'b0001;
    #10
    D=4'b0010;
    #10
    D=4'b0011;
    #10
    D=4;
    #10
    D=5;
    #10
    D=6;
    #10
    D=7;
    #10
    D=8;
    #10
    D=9;
    #10
    D=10;
    #10
    D=11;
    #10
    D=12;
    #10
    D=13;
    #10
    D=14;
    #10
    D=15;
    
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
