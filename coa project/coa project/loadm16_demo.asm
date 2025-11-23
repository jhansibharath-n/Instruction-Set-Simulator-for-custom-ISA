; LOADM16 (Load from memory 16-bit) Demo
PRINT "LOADM16 Demo"
PRINT "First, storing a value in memory..."
PRINT "Enter low byte to store (0-255):"
IN R1        ; Get low byte
PRINT "Enter high byte to store (0-255):"
IN R2        ; Get high byte
PRINT "Enter memory address (0-255):"
IN R5        ; Get memory address
STORE16 R1, R5     ; Store 16-bit value at address
PRINT "Now loading it back..."
LOADM16 R3, R5     ; Load 16-bit value from address into R3:R4 pair
OUT R3       ; Print low byte
OUT R4       ; Print high byte
PRINT "Loaded 16-bit value from memory"
HALT
