; int_to_binary.asm — input integer and print binary
IN R1

LOAD R2, 128
PRINT "Binary:"

loop:
    MOV R3, R1
    AND R3, R2
    CMP R3, 0
    JZ print0
    PUTC "1"
    JMP nextbit

print0:
    PUTC "0"

nextbit:
    SHR R2
    CMP R2, 0
    JNZ loop

PRINT ""
HALT
