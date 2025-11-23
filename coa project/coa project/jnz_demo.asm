; JNZ (Jump if Not Zero) Demo
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JNZ not_zero
PRINT "Number is zero"
JMP end

not_zero:
PRINT "Number is not zero!"

end:
HALT

