// Code your testbench here
// or browse Examples
/*Settings
1. Aldec Riviera Pro 2020.04
2. Open EPWave after run if not
*/
`timescale 1ns/1ns
module comparator_1();
  // constants
  
  // general purpose registers
  reg I2;
  reg I1 ;
  reg I0 ;

   
  // wires

  wire O2;
  wire O1;
  wire O0;

  // assign statements (if any)
  Comparator uut(
    .I2(I2),
    .I1(I1),
    .I0(I0),
    .O2(O2),
    .O1(O1),
    .O0(O0)
  );

  initial    
  begin
    I2=0;
	I1=0;
    I0=0;

    #100;   
	
    I2=0;
	I1=0;
    I0=1;

    #100;
    
    I2=0;
	I1=1;
    I0=0;

    #100;
    
    I2=0;
	I1=1;
    I0=1;
	
    #100
    
    I2=1;
	I1=0;
    I0=0;

    #100;   
	
    I2=1;
	I1=0;
    I0=1;

    #100;
    
    I2=1;
	I1=1;
    I0=0;

    #100;
    
    I2=1;
	I1=1;
    I0=1;
  end 
    
  initial 
  begin
    $display("Starting Testbench...");
    #1000;
    $finish();
  end

  initial 
  begin
    // Required to dump signals to EPWave
    $dumpfile("dump.vcd");
    $dumpvars(1);
  end
endmodule
