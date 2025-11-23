; JMP (Jump) Demo
PRINT "Before jump"
JMP jump_label
PRINT "This won't print"

jump_label:
PRINT "After jump - Jump successful!"
HALT

