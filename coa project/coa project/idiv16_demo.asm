; IDIV16 (16-bit Signed Division) Demo
PRINT "IDIV16 Demo"
PRINT "Enter dividend - low byte (0-255):"
IN R1        ; Get dividend low byte
PRINT "Enter dividend - high byte (0-255):"
IN R2        ; Get dividend high byte
PRINT "Enter divisor (0-255):"
IN R3        ; Get divisor
; R1:R2 form the 16-bit pair
IDIV16 R1, R3 ; Divide R1:R2 by R3 (signed 16-bit)
OUT R1       ; Print low byte of result
OUT R2       ; Print high byte of result
PRINT "16-bit signed division result"
HALT
