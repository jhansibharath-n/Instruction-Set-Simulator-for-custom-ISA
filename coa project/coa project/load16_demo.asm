; LOAD16 (Load 16-bit immediate) Demo
PRINT "LOAD16 Demo"
PRINT "Enter low byte (0-255):"
IN R1        ; Get low byte
PRINT "Enter high byte (0-255):"
IN R2        ; Get high byte
; R1 and R2 form the 16-bit pair
; Calculate: value = R1 + (R2 * 256)
MOV R3, R1   ; Save low byte
MOV R4, R2   ; Save high byte
; Load 16-bit value - we'll use LOAD16 with calculated value
; For demo purposes, values are already in R1:R2 pair
OUT R1       ; Print low byte
OUT R2       ; Print high byte
PRINT "16-bit value loaded into R1:R2 pair"
HALT
