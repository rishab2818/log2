with Ada.Unchecked_Conversion;
package Log2_Pkg is

   Type Float_Bits is mod 2**32;

   function To_Bits  is new Ada.Unchecked_Conversion(Float, Float_Bits);
   function To_Float is new Ada.Unchecked_Conversion(Float_Bits, Float);

   function Log2_RT (X : Float) return Float;

end Log2_Pkg;
