# Comprehensive Analysis of Log2 Implementation

## 1. Introduction
This document presents a detailed study of a custom `Log2_RT` (Logarithm Base 2) implementation for the Ada programming language. The study covers the mathematical derivation, computer science principles (IEEE 754), algorithmic implementation, and a rigorous error analysis based on operational testing.

## 2. Computer Science Foundation
The algorithm relies heavily on the **IEEE 754 Floating-Point Standard**.

### Data Representation
A 32-bit floating-point number $X$ is represented as:
$$ X = (-1)^S \times 1.M \times 2^{E - 127} $$

Where:
- **S (Sign Bit)**: Bit 31. ($0$ for positive, $1$ for negative).
- **E (Exponent)**: Bits 23-30. Biased by 127.
- **M (Mantissa)**: Bits 0-22. The fractional part of the significand.

### Bit Manipulation
The code uses `Ada.Unchecked_Conversion` to reinterpret the memory of a `Float` as a 32-bit modular integer (`mod 2**32`). This allows direct extraction of $E$ and $M$ without expensive mathematical operations.

- **Exponent Extraction**: `(Bits / 2**23) mod 2**8` isolates the 8 exponent bits.
- **Mantissa Reconstruction**: `(Bits mod 2**23)` extracts the fractional bits. The algorithm then logically ORs `2**23` to restore the implicit leading '1'.

## 3. Mathematics Behind the Algorithm

The calculation of $\log_2(X)$ is broken down using the property:
$$ \log_2(X) = \log_2(2^E \times M) = E + \log_2(M) $$
where $M \in [1.0, 2.0)$.

### 3.1 Range Reduction
To improve convergence, the domain of $M$ is reduced further. The implementation uses **symmetric range reduction**.
If $M > \sqrt{2}$ ($\approx 1.414$), the algorithm adjusts:
$$ M' = M / 2 $$
$$ E' = E + 1 $$
This shifts the domain of $M$ to $[\frac{1}{\sqrt{2}}, \sqrt{2}]$, which is centered around 1.0.

### 3.2 Variable Transformation
The algorithm computes $\ln(M)$ first and then scales to $\log_2(M)$.
It uses the transform variable $Y$:
$$ Y = \frac{M - 1}{M + 1} $$
Using the identity:
$$ \ln(M) = 2 \times \text{artanh}(Y) = 2 \left( Y + \frac{Y^3}{3} + \frac{Y^5}{5} + \dots \right) $$

### 3.3 Minimax Polynomial Approximation
Instead of a Taylor series (which converges slowly at the edges), the code uses a **Minimax Polynomial** of degree 7 to approximate $\text{artanh}(Y) / Y$.

$$ P(Y) \approx Y \times (A_1 + A_3 Y^2 + A_5 Y^4 + A_7 Y^6) $$

The coefficients used are:
- $A_1 = 0.99999994$ (Theoretical: $1.0$)
- $A_3 = 0.33333331$ (Theoretical: $1/3$)
- $A_5 = 0.19999999$ (Theoretical: $1/5$)
- $A_7 = 0.14285713$ (Theoretical: $1/7$)

These slightly perturbed values minimize the maximum error over the interval.

## 4. Operational Study

### Test Parameters
- **Range Tested**: `0.00001` to `3.4028E+38` (Float'Last).
- **Step Strategy**: Geometric progression (multiplying input by 1.2 to 1.5) to cover 40+ orders of magnitude.
- **Reference**: `Ada.Numerics.Generic_Elementary_Functions.Log(X, 2.0)`

### Visual Analysis
The following plots illustrate the performance of the algorithm:

**1. Operational Range Comparison**
The custom implementation tracks the expected logarithmic curve perfectly across the entire positive range.
![Comparison](file:///d:/github/LOG/log2_comparison.png)

**2. Absolute Error**
The absolute difference $|\text{Log2\_RT}(X) - \text{Standard\_Log}(X)|$ remains consistently low, peaking around $5 \times 10^{-7}$.
![Absolute Error](file:///d:/github/LOG/log2_abs_error.png)

## 5. Limitations and Error Points

Based on the study and code analysis, the following limitations exist:

### 5.1 Subnormal Numbers ($|X| < 1.175 \times 10^{-38}$)
- **Behavior**: The code assumes an implicit '1' in the mantissa. For subnormal numbers (where the exponent field is 0), this assumption fails.
- **Error Value**: The function returns approx `-127.0` (bias value) instead of the correct large negative magnitude.
- **Impact**: **FAILURE** for subnormal inputs.

### 5.2 Zero Input ($X = 0.0$)
- **Behavior**: $E = 0 - 127 = -127$. Mantissa becomes 1.0 (artificial).
- **Result**: Returns $\approx -127.0$.
- **Correct Mathematical Value**: $-\infty$.
- **Impact**: **FAILURE**.

### 5.3 Negative Input ($X < 0.0$)
- **Behavior**: The bit extraction ignores the sign bit (Bit 31) for the exponent/mantissa logic, effectively processing $|X|$.
- **Result**: Returns $\text{Log2}(|X|)$.
- **Correct Mathematical Value**: Undefined (NaN) for real log.
- **Impact**: **FAILURE** (Silent error).

### 5.4 Infinity and NaN
- **Behavior**: Treated as numbers with Exponent=255.
- **Result**: Returns a finite large value (approx 128.0) instead of Inf/NaN.
- **Impact**: **FAILURE**.

## 6. Conclusion
The `Log2_RT` implementation is a highly optimized, high-performance approximation suitable for **Normal Positive Floating-Point Numbers**.

- **Accuracy**: High (Error $\approx 10^{-7}$).
- **Performance**: High (Avoids expensive divisions/roots except for final polynomial).
- **Safety**: **Low**. Lacks guards for edge cases (0, Negative, Inf, Subnormal).

**Recommendation**: Use strict range guards or wrappers when using this in production to prevent processing invalid inputs.
