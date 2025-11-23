; JZ (Jump if Zero) Demo
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JZ is_zero
PRINT "Number is not zero"
JMP end

is_zero:
PRINT "Number is zero!"

end:
HALT

