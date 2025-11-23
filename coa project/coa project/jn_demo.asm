; JN (Jump if Negative) Demo
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JN is_neg
PRINT "Number is positive or zero"
JMP end

is_neg:
PRINT "Number is negative!"

end:
HALT

