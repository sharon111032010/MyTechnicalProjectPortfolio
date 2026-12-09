

`timescale 1ns/1ns
module nand_test();
  // constants
  
  // general purpose registers
  reg [3:0]I;
  reg [3:0]O;

  // assign statements (if any)
  Comparator uut(
    .I(I),
    .O(O)
  );

  initial    
  begin
    I=4'b1101;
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
