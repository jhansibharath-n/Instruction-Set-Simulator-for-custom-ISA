; SUB16 (16-bit Subtraction) Demo
PRINT "SUB16 Demo"
PRINT "Enter first number - low byte (0-255):"
IN R1        ; Get first number low byte
PRINT "Enter first number - high byte (0-255):"
IN R2        ; Get first number high byte
PRINT "Enter value to subtract (0-255):"
IN R3        ; Get value to subtract
; R1:R2 form the 16-bit pair
SUB16 R1, R3 ; Subtract R3 from R1:R2 pair
OUT R1       ; Print low byte of result
OUT R2       ; Print high byte of result
PRINT "16-bit subtraction result"
HALT
