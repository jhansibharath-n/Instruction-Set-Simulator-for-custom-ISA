; Fibonacci Sequence: store first 10 numbers at MEM[300..309]

LOAD R1, 0        ; fib(0)
LOAD R2, 1        ; fib(1)
STORE R1, 300
STORE R2, 301

LOAD R3, 2        ; counter i = 2
LOAD R4, 10       ; limit = 10

fib_loop:
CMP R3, R4
JZ end

MOV R5, R1        ; R5 = R1
ADD R5, R2        ; R5 = R1 + R2
MOV R6, 300       ; compute address: 300 + i
ADD R6, R3
STORE R5, R6      ; memory[300 + i] = fib(i)

MOV R1, R2        ; shift
MOV R2, R5

INC R3            ; i++

JMP fib_loop

end:
HALT
