; STORE16 (Store 16-bit value) Demo
PRINT "STORE16 Demo"
PRINT "Enter low byte (0-255):"
IN R1        ; Get low byte
PRINT "Enter high byte (0-255):"
IN R2        ; Get high byte
PRINT "Enter memory address (0-255):"
IN R3        ; Get memory address
; R1:R2 form the 16-bit value to store
STORE16 R1, R3     ; Store 16-bit value at address in R3
PRINT "16-bit value stored at memory address:"
OUT R3       ; Print the address
HALT
