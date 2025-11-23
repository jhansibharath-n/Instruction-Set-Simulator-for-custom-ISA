; ADD16 (16-bit Addition) Demo
PRINT "ADD16 Demo"
PRINT "Enter first number - low byte (0-255):"
IN R1        ; Get first number low byte
PRINT "Enter first number - high byte (0-255):"
IN R2        ; Get first number high byte
PRINT "Enter value to add (0-255):"
IN R3        ; Get value to add
; R1:R2 form the 16-bit pair
ADD16 R1, R3 ; Add R3 to R1:R2 pair
OUT R1       ; Print low byte of result
OUT R2       ; Print high byte of result
PRINT "16-bit addition result"
HALT
