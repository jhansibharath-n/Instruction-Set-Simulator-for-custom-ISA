; IMUL16 (16-bit Signed Multiplication) Demo
PRINT "IMUL16 Demo"
PRINT "Enter first number - low byte (0-255):"
IN R1        ; Get first number low byte
PRINT "Enter first number - high byte (0-255):"
IN R2        ; Get first number high byte
PRINT "Enter value to multiply (0-255):"
IN R3        ; Get value to multiply
; R1:R2 form the 16-bit pair
IMUL16 R1, R3 ; Multiply R1:R2 by R3 (signed 16-bit)
OUT R1       ; Print low byte of result
OUT R2       ; Print high byte of result
PRINT "16-bit signed multiplication result"
HALT
