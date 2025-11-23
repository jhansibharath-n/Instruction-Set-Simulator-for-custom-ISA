; JP (Jump if Positive) Demo
IN R1        ; Input number
CMP R1, 0    ; Compare with 0
JP is_pos
PRINT "Number is negative or zero"
JMP end

is_pos:
PRINT "Number is positive!"

end:
HALT

