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
  reg Clk , D ;
  reg [3:0] Q2;

  // assign statements (if any)
  shift_reg_for uut(
    .Clk(Clk),
    .D(D),
    .Q2(Q2)
  );

  initial    
  begin
    
    Clk=1'b0; //A=0
    D=1'b0;//B=0 
    #110;   
	Clk=1'b1; //A=0
    D=1'b1;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b1;//B=0
    #110;   
	Clk=1'b1; //A=0
    D=1'b0;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b0;//B=0    
    #110;   
	Clk=1'b1; //A=0
    D=1'b1;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b1;//B=0   
    #110;   
	Clk=1'b1; //A=0
    D=1'b0;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b0;//B=0   
    #110;   
	Clk=1'b1; //A=0
	D=1'b1;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b1;//B=0    
    #110;   
	Clk=1'b1; //A=0
    D=1'b1;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b1;//B=0
    #110;
    Clk=1'b1; //A=0
	D=1'b0;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b0;//B=0    
    #110;   
	Clk=1'b1; //A=0
    D=1'b0;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b0;//B=0
    #110;
    Clk=1'b1; //A=0
	D=1'b1;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b1;//B=0    
    #110;   
	Clk=1'b1; //A=0
    D=1'b1;//B=0 
    #110;   
	Clk=1'b0;//A=0
    D=1'b1;//B=0
    #110;
    Clk=1'b1; //A=0
  end 
    
  initial 
  begin
    $display("Starting Testbench...");
    #4000;
    $finish();
  end

  initial 
  begin
    // Required to dump signals to EPWave
    $dumpfile("dump.vcd");
    $dumpvars(1);
  end
endmodule
