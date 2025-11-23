; IMUL (Signed Multiplication) Demo
IN R1        ; First number
IN R2        ; Second number
IMUL R1, R2  ; R1:R2 = R1 * R2 (16-bit result)
OUT R1       ; Print low byte
OUT R2       ; Print high byte
HALT

