; fibonacci_iter.asm - first 10 fib numbers stored at MEM[100..109]
LOAD R1, 0       ; f0
LOAD R2, 1       ; f1
STORE R1, 100
STORE R2, 101
LOAD R3, 2       ; i = 2
LOAD R4, 10      ; n = 10
loop:
    CMP R3, R4
    JZ end
    ; R5 = R1 + R2
    MOV R5, R1
    ADD R5, R2
    ; store at 100 + i -> compute address in R6 then STORE
    MOV R6, 100
    ADD R6, R3
    STORE R5, R6
    ; shift
    MOV R1, R2
    MOV R2, R5
    INC R3
    JMP loop
end:
HALT
