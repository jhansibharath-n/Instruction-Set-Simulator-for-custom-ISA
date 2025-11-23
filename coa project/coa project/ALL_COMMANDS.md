# All Instruction Demo Files - Commands

Each instruction has its own file. Use these commands to run them:

## Arithmetic Operations

### 1. DIV (Division)
```powershell
python rcpu_final.py div_demo.asm
```
**Input:** 2 numbers (dividend, divisor)  
**Output:** Division result

### 2. IMUL (Signed Multiplication)
```powershell
python rcpu_final.py imul_demo.asm
```
**Input:** 2 numbers  
**Output:** 16-bit multiplication result (low byte, high byte)

### 3. IDIV (Signed Division)
```powershell
python rcpu_final.py idiv_demo.asm
```
**Input:** 2 numbers (dividend, divisor)  
**Output:** Signed division result

---

## Bitwise Operations

### 4. AND (Bitwise AND)
```powershell
python rcpu_final.py and_demo.asm
```
**Input:** 2 numbers  
**Output:** AND result

### 5. OR (Bitwise OR)
```powershell
python rcpu_final.py or_demo.asm
```
**Input:** 2 numbers  
**Output:** OR result

### 6. XOR (Bitwise XOR)
```powershell
python rcpu_final.py xor_demo.asm
```
**Input:** 2 numbers  
**Output:** XOR result

### 7. NOT (Bitwise NOT)
```powershell
python rcpu_final.py not_demo.asm
```
**Input:** 1 number  
**Output:** NOT result

---

## Shift Operations

### 8. SHL (Shift Left)
```powershell
python rcpu_final.py shl_demo.asm
```
**Input:** 1 number  
**Output:** Number shifted left by 1

### 9. SHR (Shift Right)
```powershell
python rcpu_final.py shr_demo.asm
```
**Input:** 1 number  
**Output:** Number shifted right by 1

---

## Comparison & Control Flow

### 10. CMP (Compare)
```powershell
python rcpu_final.py cmp_demo.asm
```
**Input:** 2 numbers  
**Output:** "Comparison done" message

### 11. JMP (Jump)
```powershell
python rcpu_final.py jmp_demo.asm
```
**Input:** None  
**Output:** Shows jump execution

### 12. JZ (Jump if Zero)
```powershell
python rcpu_final.py jz_demo.asm
```
**Input:** 1 number  
**Output:** Message based on whether number is zero

### 13. JNZ (Jump if Not Zero)
```powershell
python rcpu_final.py jnz_demo.asm
```
**Input:** 1 number  
**Output:** Message based on whether number is not zero

### 14. JN (Jump if Negative)
```powershell
python rcpu_final.py jn_demo.asm
```
**Input:** 1 number  
**Output:** Message based on whether number is negative

### 15. JP (Jump if Positive)
```powershell
python rcpu_final.py jp_demo.asm
```
**Input:** 1 number  
**Output:** Message based on whether number is positive

---

## Stack Operations

### 16. PUSH
```powershell
python rcpu_final.py push_demo.asm
```
**Input:** 1 number  
**Output:** "Value pushed to stack" message

### 17. POP
```powershell
python rcpu_final.py pop_demo.asm
```
**Input:** None (uses pre-loaded value)  
**Output:** Popped value

### 18. CALL and RET
```powershell
python rcpu_final.py call_ret_demo.asm
```
**Input:** None  
**Output:** Shows function call and return

---

## Increment/Decrement

### 19. INC (Increment)
```powershell
python rcpu_final.py inc_demo.asm
```
**Input:** 1 number  
**Output:** Number + 1

### 20. DEC (Decrement)
```powershell
python rcpu_final.py dec_demo.asm
```
**Input:** 1 number  
**Output:** Number - 1

---

## I/O Operations

### 21. PRINT
```powershell
python rcpu_final.py print_demo.asm
```
**Input:** None  
**Output:** Prints "Hello World!"

### 22. IN
```powershell
python rcpu_final.py in_demo.asm
```
**Input:** 1 number (when prompted)  
**Output:** "Input received" and the input value

### 23. OUT
```powershell
python rcpu_final.py out_demo.asm
```
**Input:** 1 number  
**Output:** The input number

### 24. PUTC
```powershell
python rcpu_final.py putc_demo.asm
```
**Input:** None  
**Output:** Prints characters "ABC"

---

## Quick Reference

| File | Instruction | Inputs | Command |
|------|------------|--------|---------|
| `div_demo.asm` | DIV | 2 | `python rcpu_final.py div_demo.asm` |
| `imul_demo.asm` | IMUL | 2 | `python rcpu_final.py imul_demo.asm` |
| `idiv_demo.asm` | IDIV | 2 | `python rcpu_final.py idiv_demo.asm` |
| `and_demo.asm` | AND | 2 | `python rcpu_final.py and_demo.asm` |
| `or_demo.asm` | OR | 2 | `python rcpu_final.py or_demo.asm` |
| `xor_demo.asm` | XOR | 2 | `python rcpu_final.py xor_demo.asm` |
| `not_demo.asm` | NOT | 1 | `python rcpu_final.py not_demo.asm` |
| `shl_demo.asm` | SHL | 1 | `python rcpu_final.py shl_demo.asm` |
| `shr_demo.asm` | SHR | 1 | `python rcpu_final.py shr_demo.asm` |
| `cmp_demo.asm` | CMP | 2 | `python rcpu_final.py cmp_demo.asm` |
| `jmp_demo.asm` | JMP | 0 | `python rcpu_final.py jmp_demo.asm` |
| `jz_demo.asm` | JZ | 1 | `python rcpu_final.py jz_demo.asm` |
| `jnz_demo.asm` | JNZ | 1 | `python rcpu_final.py jnz_demo.asm` |
| `jn_demo.asm` | JN | 1 | `python rcpu_final.py jn_demo.asm` |
| `jp_demo.asm` | JP | 1 | `python rcpu_final.py jp_demo.asm` |
| `push_demo.asm` | PUSH | 1 | `python rcpu_final.py push_demo.asm` |
| `pop_demo.asm` | POP | 0 | `python rcpu_final.py pop_demo.asm` |
| `call_ret_demo.asm` | CALL/RET | 0 | `python rcpu_final.py call_ret_demo.asm` |
| `inc_demo.asm` | INC | 1 | `python rcpu_final.py inc_demo.asm` |
| `dec_demo.asm` | DEC | 1 | `python rcpu_final.py dec_demo.asm` |
| `print_demo.asm` | PRINT | 0 | `python rcpu_final.py print_demo.asm` |
| `in_demo.asm` | IN | 1 | `python rcpu_final.py in_demo.asm` |
| `out_demo.asm` | OUT | 1 | `python rcpu_final.py out_demo.asm` |
| `putc_demo.asm` | PUTC | 0 | `python rcpu_final.py putc_demo.asm` |

---

## 16-Bit Instructions

### 25. LOAD16 (Load 16-bit immediate)
```powershell
python rcpu_final.py load16_demo.asm
```
**Input:** None  
**Output:** Loads 16-bit value into register pair (R1:R2)

### 26. STORE16 (Store 16-bit value)
```powershell
python rcpu_final.py store16_demo.asm
```
**Input:** None  
**Output:** Stores 16-bit value to memory

### 27. LOADM16 (Load from memory 16-bit)
```powershell
python rcpu_final.py loadm16_demo.asm
```
**Input:** None  
**Output:** Loads 16-bit value from memory

### 28. ADD16 (16-bit Addition)
```powershell
python rcpu_final.py add16_demo.asm
```
**Input:** 1 number (optional, for demonstration)  
**Output:** 16-bit addition result

### 29. SUB16 (16-bit Subtraction)
```powershell
python rcpu_final.py sub16_demo.asm
```
**Input:** None  
**Output:** 16-bit subtraction result

### 30. IMUL16 (16-bit Signed Multiplication)
```powershell
python rcpu_final.py imul16_demo.asm
```
**Input:** None  
**Output:** 16-bit signed multiplication result

### 31. IDIV16 (16-bit Signed Division)
```powershell
python rcpu_final.py idiv16_demo.asm
```
**Input:** None  
**Output:** 16-bit signed division result

---

## Complete Quick Reference (Including 16-bit)

| File | Instruction | Inputs | Command |
|------|------------|--------|---------|
| `div_demo.asm` | DIV | 2 | `python rcpu_final.py div_demo.asm` |
| `imul_demo.asm` | IMUL | 2 | `python rcpu_final.py imul_demo.asm` |
| `idiv_demo.asm` | IDIV | 2 | `python rcpu_final.py idiv_demo.asm` |
| `and_demo.asm` | AND | 2 | `python rcpu_final.py and_demo.asm` |
| `or_demo.asm` | OR | 2 | `python rcpu_final.py or_demo.asm` |
| `xor_demo.asm` | XOR | 2 | `python rcpu_final.py xor_demo.asm` |
| `not_demo.asm` | NOT | 1 | `python rcpu_final.py not_demo.asm` |
| `shl_demo.asm` | SHL | 1 | `python rcpu_final.py shl_demo.asm` |
| `shr_demo.asm` | SHR | 1 | `python rcpu_final.py shr_demo.asm` |
| `cmp_demo.asm` | CMP | 2 | `python rcpu_final.py cmp_demo.asm` |
| `jmp_demo.asm` | JMP | 0 | `python rcpu_final.py jmp_demo.asm` |
| `jz_demo.asm` | JZ | 1 | `python rcpu_final.py jz_demo.asm` |
| `jnz_demo.asm` | JNZ | 1 | `python rcpu_final.py jnz_demo.asm` |
| `jn_demo.asm` | JN | 1 | `python rcpu_final.py jn_demo.asm` |
| `jp_demo.asm` | JP | 1 | `python rcpu_final.py jp_demo.asm` |
| `push_demo.asm` | PUSH | 1 | `python rcpu_final.py push_demo.asm` |
| `pop_demo.asm` | POP | 0 | `python rcpu_final.py pop_demo.asm` |
| `call_ret_demo.asm` | CALL/RET | 0 | `python rcpu_final.py call_ret_demo.asm` |
| `inc_demo.asm` | INC | 1 | `python rcpu_final.py inc_demo.asm` |
| `dec_demo.asm` | DEC | 1 | `python rcpu_final.py dec_demo.asm` |
| `print_demo.asm` | PRINT | 0 | `python rcpu_final.py print_demo.asm` |
| `in_demo.asm` | IN | 1 | `python rcpu_final.py in_demo.asm` |
| `out_demo.asm` | OUT | 1 | `python rcpu_final.py out_demo.asm` |
| `putc_demo.asm` | PUTC | 0 | `python rcpu_final.py putc_demo.asm` |
| `load16_demo.asm` | LOAD16 | 0 | `python rcpu_final.py load16_demo.asm` |
| `store16_demo.asm` | STORE16 | 0 | `python rcpu_final.py store16_demo.asm` |
| `loadm16_demo.asm` | LOADM16 | 0 | `python rcpu_final.py loadm16_demo.asm` |
| `add16_demo.asm` | ADD16 | 0 | `python rcpu_final.py add16_demo.asm` |
| `sub16_demo.asm` | SUB16 | 0 | `python rcpu_final.py sub16_demo.asm` |
| `imul16_demo.asm` | IMUL16 | 0 | `python rcpu_final.py imul16_demo.asm` |
| `idiv16_demo.asm` | IDIV16 | 0 | `python rcpu_final.py idiv16_demo.asm` |

---

## Example: Run All Instructions

You can test them one by one:

```powershell
# Test division
python rcpu_final.py div_demo.asm

# Test AND operation
python rcpu_final.py and_demo.asm

# Test increment
python rcpu_final.py inc_demo.asm

# ... and so on
```

Each file is independent and can be run separately!

