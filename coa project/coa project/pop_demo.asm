; POP Demo
; First push a value, then pop it
LOAD R1, 100
PUSH R1      ; Push value onto stack
POP R2       ; Pop from stack to R2
OUT R2       ; Print popped value
HALT

