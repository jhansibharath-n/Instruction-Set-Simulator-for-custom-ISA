; All Instructions Demo - Interactive Version
; Each instruction asks for user input and shows output

PRINT "=== ALL INSTRUCTIONS DEMO ==="
PRINT ""

; === DIVISION ===
PRINT "1. DIVISION:"
IN R1        ; First number
IN R2        ; Second number (divisor)
DIV R1, R2   ; R1 = R1 / R2
OUT R1       ; Print result
PRINT ""

; === IMUL (Signed Multiplication) ===
PRINT "2. IMUL (Signed Multiplication):"
IN R1        ; First number
IN R2        ; Second number
IMUL R1, R2  ; R1:R2 = R1 * R2 (16-bit result)
OUT R1       ; Print low byte
PRINT ""

; === IDIV (Signed Division) ===
PRINT "3. IDIV (Signed Division):"
IN R1        ; Dividend
IN R2        ; Divisor
IDIV R1, R2  ; R1 = R1 / R2 (signed)
OUT R1       ; Print result
PRINT ""

; === AND ===
PRINT "4. AND Operation:"
IN R1        ; First number
IN R2        ; Second number
AND R1, R2   ; R1 = R1 AND R2
OUT R1       ; Print result
PRINT ""

; === OR ===
PRINT "5. OR Operation:"
IN R1        ; First number
IN R2        ; Second number
OR R1, R2    ; R1 = R1 OR R2
OUT R1       ; Print result
PRINT ""

; === XOR ===
PRINT "6. XOR Operation:"
IN R1        ; First number
IN R2        ; Second number
XOR R1, R2   ; R1 = R1 XOR R2
OUT R1       ; Print result
PRINT ""

; === NOT ===
PRINT "7. NOT Operation:"
IN R1        ; Input number
NOT R1       ; R1 = NOT R1
OUT R1       ; Print result
PRINT ""

; === SHL (Shift Left) ===
PRINT "8. SHL (Shift Left):"
IN R1        ; Input number
SHL R1       ; R1 = R1 << 1
OUT R1       ; Print result
PRINT ""

; === SHR (Shift Right) ===
PRINT "9. SHR (Shift Right):"
IN R1        ; Input number
SHR R1       ; R1 = R1 >> 1
OUT R1       ; Print result
PRINT ""

; === CMP (Compare) ===
PRINT "10. CMP (Compare):"
IN R1        ; First number
IN R2        ; Second number
CMP R1, R2   ; Compare R1 and R2
PRINT "Comparison done"
PRINT ""

; === JMP (Jump) ===
PRINT "11. JMP (Jump):"
JMP jump_demo
PRINT "This won't print"

jump_demo:
PRINT "Jump successful!"
PRINT ""

; === JZ (Jump if Zero) ===
PRINT "12. JZ (Jump if Zero):"
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JZ is_zero
PRINT "Not zero"
JMP jz_done

is_zero:
PRINT "Is zero!"

jz_done:
PRINT ""

; === JNZ (Jump if Not Zero) ===
PRINT "13. JNZ (Jump if Not Zero):"
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JNZ not_zero
PRINT "Is zero"
JMP jnz_done

not_zero:
PRINT "Not zero!"

jnz_done:
PRINT ""

; === JN (Jump if Negative) ===
PRINT "14. JN (Jump if Negative):"
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JN is_neg
PRINT "Positive or zero"
JMP jn_done

is_neg:
PRINT "Negative!"

jn_done:
PRINT ""

; === JP (Jump if Positive) ===
PRINT "15. JP (Jump if Positive):"
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JP is_pos
PRINT "Negative or zero"
JMP jp_done

is_pos:
PRINT "Positive!"

jp_done:
PRINT ""

; === PUSH ===
PRINT "16. PUSH:"
IN R1        ; Input number
PUSH R1      ; Push R1 onto stack
PRINT "Pushed to stack"
PRINT ""

; === POP ===
PRINT "17. POP:"
POP R2       ; Pop from stack to R2
OUT R2       ; Print popped value
PRINT ""

; === CALL and RET ===
PRINT "18. CALL and RET:"
CALL my_func
PRINT "Returned from function"
PRINT ""

; === INC (Increment) ===
PRINT "19. INC (Increment):"
IN R1        ; Input number
INC R1       ; R1 = R1 + 1
OUT R1       ; Print result
PRINT ""

; === DEC (Decrement) ===
PRINT "20. DEC (Decrement):"
IN R1        ; Input number
DEC R1       ; R1 = R1 - 1
OUT R1       ; Print result
PRINT ""

; === PRINT ===
PRINT "21. PRINT:"
PRINT "Hello World!"
PRINT ""

; === IN ===
PRINT "22. IN:"
IN R1        ; Get input
PRINT "Input received"
PRINT ""

; === OUT ===
PRINT "23. OUT:"
IN R1        ; Get input
OUT R1       ; Print it
PRINT ""

; === PUTC ===
PRINT "24. PUTC:"
PUTC "A"
PUTC "B"
PUTC "C"
PRINT ""
PRINT "Done!"

PRINT ""
PRINT "=== ALL INSTRUCTIONS COMPLETED ==="
HALT

; Function for CALL/RET demo
my_func:
PRINT "Inside function!"
RET
