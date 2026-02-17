with Log2_Pkg; use Log2_Pkg;
with Ada.Numerics.Generic_Elementary_Functions;
with Ada.Text_IO; use Ada.Text_IO;
with Ada.Float_Text_IO; use Ada.Float_Text_IO;
with Ada.Integer_Text_IO; use Ada.Integer_Text_IO;

procedure Test is
   package Float_Math is new Ada.Numerics.Generic_Elementary_Functions (Float);
   use Float_Math;
   
   Log2_Std    : Float;
   Log2_Custom : Float;
   Input       : Float;
   Step        : constant Float := 0.1; -- Unused now
   Max_Value   : constant Float := Float'Last; 
   
   -- CSV file
   File : Ada.Text_IO.File_Type;
   
begin
   Create(File, Out_File, "log2_study.csv");
   
   -- CSV Header
   Put_Line(File, "Input,Log2_Custom,Log2_Std,Difference");
   
   Input := 0.00001;
   while Input <= Max_Value loop
      
      -- Skip non-positive values for log
      if Input > 0.0 then
         Log2_Custom := Log2_RT(Input);
         Log2_Std    := Log(Base => 2.0, X => Input);
         
         -- Write CSV row
         Put(File, Input, Fore => 0, Aft => 8, Exp => 0);
         Put(File, ",");
         Put(File, Log2_Custom, Fore => 0, Aft => 8, Exp => 0);
         Put(File, ",");
         Put(File, Log2_Std, Fore => 0, Aft => 8, Exp => 0);
         Put(File, ",");
         -- Use Put for Difference as well to avoid Image string length issues
         Put(File, Log2_Custom - Log2_Std, Fore => 0, Aft => 8, Exp => 0);
         New_Line(File);
      end if;
      
      -- Geometric progression to cover the range 10^-5 to 10^38
      -- Input * 1.1 gives ~500 points per decade, sufficient for plotting
      if Input < 1.0 then
          -- Finer steps near zero? No, geometric is fine suitable for log scale
          Input := Input * 1.5; 
      else
          Input := Input * 1.2;
      end if;
      
      -- Safety break if infinite or NaN
      exit when Input > Max_Value / 1.1;
   end loop;
   
   Close(File);
   Put_Line("Study complete. Results in log2_study.csv");
end Test;
