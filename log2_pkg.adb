package body Log2_Pkg is

   function Log2_RT (X : Float) return Float is

      Bits      : Float_Bits := To_Bits(X);
      Exp_Field : Float_Bits := (Bits / 2**23) mod 2**8;
      Mantissa  : Float_Bits := Bits mod 2**23;

      E         : Integer;
      M         : Float;
      Y         : Float;
      Y2        : Float;
      Poly      : Float;

      Sqrt2     : constant Float := 1.41421356237;
      Inv_Ln2   : constant Float := 1.44269504089;

      A1 : constant Float := 0.99999994;
      A3 : constant Float := 0.33333331;
      A5 : constant Float := 0.19999999;
      A7 : constant Float := 0.14285713;

   begin

      -- Extract exponent
      E := Integer(Exp_Field) - 127;

      -- Reconstruct mantissa
      Mantissa := Mantissa or 2**23;
      M := Float(Mantissa) / Float(2**23);

      -- Improved symmetric range reduction
      if M > Sqrt2 then
         M := M * 0.5;
         E := E + 1;
      end if;

      -- Symmetric transform
      Y := (M - 1.0) / (M + 1.0);
      Y2 := Y * Y;

      -- Minimax polynomial (degree 7)
      Poly := Y * (A1 + Y2 * (A3 + Y2 * (A5 + Y2 * A7)));

      -- ln(M)
      Poly := 2.0 * Poly;

      -- Convert to log2
      return Float(E) + Poly * Inv_Ln2;

   end Log2_RT;

end Log2_Pkg;
