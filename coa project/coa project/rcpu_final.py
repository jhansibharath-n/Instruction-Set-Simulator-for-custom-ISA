#!/usr/bin/env python3
"""
rcpu_final.py — Final Python ISS with IN/OUT/HALT and full label support.

Usage:
    python rcpu_final.py program.asm

If no argument provided, sample programs are printed.
"""

import sys
import re

MEM_SIZE = 256
REG_COUNT = 8

# ------ helpers ------
def mask8(x):
    return x & 0xFF

def mask16(x):
    return x & 0xFFFF

def sign8(x):
    x &= 0xFF
    return x - 256 if x & 0x80 else x

def sign16(x):
    x &= 0xFFFF
    return x - 65536 if x & 0x8000 else x

def is_reg(tok):
    return isinstance(tok, str) and tok.upper().startswith('R')

def reg_index(tok):
    tok = tok.strip().upper()
    if not tok.startswith('R'):
        raise ValueError(f"Invalid register token: {tok}")
    i = int(tok[1:])
    if i < 0 or i >= REG_COUNT:
        raise ValueError(f"Register out of range: {tok}")
    return i

def parse_num(tok, labels):
    t = tok.strip()
    if t in labels:
        return labels[t]
    if t.startswith('0x') or t.startswith('0X'):
        return int(t, 16)
    if t.startswith("'") and t.endswith("'") and len(t) == 3:
        return ord(t[1])
    return int(t)

def strip_comment(line):
    return line.split(';', 1)[0].rstrip()

def tokenize(line):
    s = strip_comment(line).strip()
    if s == '':
        return []
    if s.endswith(':'):
        return [s]
    # Replace commas with spaces, then split, preserving quoted strings
    # First extract quoted strings
    quoted_strings = []
    def replace_quoted(match):
        idx = len(quoted_strings)
        quoted_strings.append(match.group(0))
        return f'__QUOTED_{idx}__'
    
    # Replace quoted strings with placeholders
    s_no_quotes = re.sub(r'"[^"]*"', replace_quoted, s)
    # Replace commas with spaces
    s_no_quotes = s_no_quotes.replace(',', ' ')
    # Split on whitespace
    parts = s_no_quotes.split()
    # Restore quoted strings
    tokens = []
    for part in parts:
        if part.startswith('__QUOTED_') and part.endswith('__'):
            idx = int(part[9:-2])
            tokens.append(quoted_strings[idx])
        elif part:
            tokens.append(part)
    return tokens

# ------ parser (two-pass) ------
def parse_asm_file(fname):
    with open(fname, 'r') as f:
        raw = f.readlines()
    labels = {}
    token_lines = []
    instr_idx = 0
    
    for rawline in raw:
        toks = tokenize(rawline)
        if not toks:
            token_lines.append([])
            continue
            
        # Check if it's a standalone label (line ending with :)
        if len(toks) == 1 and toks[0].endswith(':'):
            lbl = toks[0][:-1]
            if lbl in labels:
                raise ValueError(f"Duplicate label: {lbl}")
            labels[lbl] = instr_idx
            token_lines.append(['LABEL', lbl])
            continue
        
        # Check for label on same line as instruction
        # But ONLY if the colon is not inside a quoted string
        stripped_line = strip_comment(rawline).strip()
        colon_pos = -1
        in_string = False
        
        for i, ch in enumerate(stripped_line):
            if ch == '"':
                in_string = not in_string
            elif ch == ':' and not in_string:
                colon_pos = i
                break
        
        if colon_pos > 0:  # Found a colon outside of strings
            left = stripped_line[:colon_pos].strip()
            right = stripped_line[colon_pos+1:].strip()
            
            if left:  # There's a label
                if left in labels:
                    raise ValueError(f"Duplicate label: {left}")
                labels[left] = instr_idx
            
            if right:  # There's an instruction after the colon
                toks = tokenize(right)
                if toks:
                    token_lines.append(toks)
                    instr_idx += 1
            continue
        
        # Normal instruction line
        token_lines.append(toks)
        instr_idx += 1
    
    # Second pass: build program
    program = []
    for toks in token_lines:
        if not toks:
            continue
        if toks[0] == 'LABEL':
            continue
        instr = toks[0].upper()
        args = toks[1:]
        program.append((instr, args))
    
    return program, labels

# ------ CPU ------
class Flags:
    def __init__(self):
        self.ZF = 0
        self.NF = 0
        self.CF = 0

class RCPU:
    def __init__(self, program, labels, trace=True):
        self.program = program
        self.labels = labels
        self.PC = 0
        self.reg = [0] * REG_COUNT
        self.reg[0] = 0
        self.reg[7] = 0xFF
        self.mem = [0] * MEM_SIZE
        self.flags = Flags()
        self.trace = trace
        self.halted = False

        self.handlers = {
            'NOP': self.i_nop, 'HALT': self.i_halt,
            'LOAD': self.i_load, 'LOADM': self.i_loadm, 'STORE': self.i_store,
            'MOV': self.i_mov,
            'ADD': self.i_add, 'SUB': self.i_sub, 'MUL': self.i_mul, 'DIV': self.i_div,
            'IMUL': self.i_imul, 'IDIV': self.i_idiv,
            'AND': self.i_and, 'OR': self.i_or, 'XOR': self.i_xor, 'NOT': self.i_not,
            'SHL': self.i_shl, 'SHR': self.i_shr,
            'CMP': self.i_cmp,
            'JMP': self.i_jmp, 'JZ': self.i_jz, 'JNZ': self.i_jnz, 'JN': self.i_jn, 'JP': self.i_jp,
            'PUSH': self.i_push, 'POP': self.i_pop, 'CALL': self.i_call, 'RET': self.i_ret,
            'INC': self.i_inc, 'DEC': self.i_dec,
            'PRINT': self.i_print, 'IN': self.i_in, 'OUT': self.i_out,
            'PUTC': self.i_putc,
            'LOAD16': self.i_load16, 'STORE16': self.i_store16, 'LOADM16': self.i_loadm16,
            'ADD16': self.i_add16, 'SUB16': self.i_sub16, 'IMUL16': self.i_imul16, 'IDIV16': self.i_idiv16,
        }

    # pair helpers
    def get_pair(self, r):
        lo = self.reg[r & 7]
        hi = self.reg[(r + 1) & 7]
        return lo | (hi << 8)

    def set_pair(self, r, val):
        val &= 0xFFFF
        self.reg[r & 7] = val & 0xFF
        self.reg[(r + 1) & 7] = (val >> 8) & 0xFF

    def update_flags8(self, val, carry=None):
        v = mask8(val)
        self.flags.ZF = 1 if v == 0 else 0
        self.flags.NF = 1 if v & 0x80 else 0
        if carry is not None:
            self.flags.CF = 1 if carry else 0

    def update_flags16(self, val, carry=None):
        v = mask16(val)
        self.flags.ZF = 1 if v == 0 else 0
        self.flags.NF = 1 if v & 0x8000 else 0
        if carry is not None:
            self.flags.CF = 1 if carry else 0

    def resolve_label_or_imm(self, tok):
        if tok in self.labels:
            return self.labels[tok]
        return parse_num(tok, self.labels)

    # --- instructions ---
    def i_nop(self, args): pass
    def i_halt(self, args):
        self.halted = True
        if self.trace:
            print("[HALT]")

    def i_load(self, args):
        rd = reg_index(args[0])
        imm = parse_num(args[1], self.labels) & 0xFF
        if rd != 0:
            self.reg[rd] = imm
            self.update_flags8(self.reg[rd])

    def i_loadm(self, args):
        rd = reg_index(args[0])
        addr_tok = args[1]
        if is_reg(addr_tok):
            addr = self.reg[reg_index(addr_tok)] & 0xFF
        else:
            addr = parse_num(addr_tok, self.labels) & 0xFF
        if rd != 0:
            self.reg[rd] = self.mem[addr]
            self.update_flags8(self.reg[rd])

    def i_store(self, args):
        rs = reg_index(args[0])
        addr_tok = args[1]
        if is_reg(addr_tok):
            addr = self.reg[reg_index(addr_tok)] & 0xFF
        else:
            addr = parse_num(addr_tok, self.labels) & 0xFF
        self.mem[addr] = mask8(self.reg[rs])

    def i_mov(self, args):
        rd = reg_index(args[0])
        src = args[1]
        if is_reg(src):
            val = self.reg[reg_index(src)]
        else:
            val = parse_num(src, self.labels) & 0xFF
        if rd != 0:
            self.reg[rd] = mask8(val)
            self.update_flags8(self.reg[rd])

    def i_add(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        val = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        if rd != 0:
            res = self.reg[rd] + val
            carry = res > 0xFF
            self.reg[rd] = mask8(res)
            self.update_flags8(self.reg[rd], carry)

    def i_sub(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        val = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        if rd != 0:
            borrow = self.reg[rd] < val
            res = (self.reg[rd] - val) & 0xFF
            self.reg[rd] = mask8(res)
            self.update_flags8(self.reg[rd], borrow)

    def i_mul(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        val = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        if rd != 0:
            self.reg[rd] = mask8(self.reg[rd] * val)
            self.update_flags8(self.reg[rd])

    def i_div(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        val = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        if val == 0:
            raise ZeroDivisionError("Division by zero")
        if rd != 0:
            self.reg[rd] = mask8(self.reg[rd] // val)
            self.update_flags8(self.reg[rd])

    def i_imul(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        a = sign8(self.reg[rd])
        b = sign8(self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF))
        prod = a * b
        self.set_pair(rd, mask16(prod))
        self.update_flags16(mask16(prod))

    def i_idiv(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        a = sign8(self.reg[rd])
        b = sign8(self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF))
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        q = int(a // b) & 0xFF
        if rd != 0:
            self.reg[rd] = q
            self.update_flags8(q)

    def i_and(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        v = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        if rd != 0:
            self.reg[rd] = mask8(self.reg[rd] & v)
            self.update_flags8(self.reg[rd])

    def i_or(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        v = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        if rd != 0:
            self.reg[rd] = mask8(self.reg[rd] | v)
            self.update_flags8(self.reg[rd])

    def i_xor(self, args):
        rd = reg_index(args[0])
        tok = args[1]
        v = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        if rd != 0:
            self.reg[rd] = mask8(self.reg[rd] ^ v)
            self.update_flags8(self.reg[rd])

    def i_not(self, args):
        rd = reg_index(args[0])
        if rd != 0:
            self.reg[rd] = mask8(~self.reg[rd])
            self.update_flags8(self.reg[rd])

    def i_shl(self, args):
        rd = reg_index(args[0])
        v = self.reg[rd]
        res = (v << 1) & 0x1FF
        if rd != 0:
            self.reg[rd] = mask8(res)
            self.update_flags8(self.reg[rd], carry=(res > 0xFF))

    def i_shr(self, args):
        rd = reg_index(args[0])
        if rd != 0:
            self.reg[rd] = (self.reg[rd] >> 1) & 0xFF
            self.update_flags8(self.reg[rd])

    def i_cmp(self, args):
        r = reg_index(args[0])
        tok = args[1]
        v = self.reg[reg_index(tok)] if is_reg(tok) else (parse_num(tok, self.labels) & 0xFF)
        res = (self.reg[r] - v) & 0x1FF
        self.flags.ZF = 1 if mask8(res) == 0 else 0
        self.flags.NF = 1 if mask8(res) & 0x80 else 0
        self.flags.CF = 1 if self.reg[r] < v else 0

    def i_jmp(self, args):
        self.PC = self.resolve_label_or_imm(args[0])

    def i_jz(self, args):
        if self.flags.ZF == 1:
            self.PC = self.resolve_label_or_imm(args[0])

    def i_jnz(self, args):
        if self.flags.ZF == 0:
            self.PC = self.resolve_label_or_imm(args[0])

    def i_jn(self, args):
        if self.flags.NF == 1:
            self.PC = self.resolve_label_or_imm(args[0])

    def i_jp(self, args):
        if self.flags.NF == 0:
            self.PC = self.resolve_label_or_imm(args[0])

    def i_push(self, args):
        r = reg_index(args[0])
        sp = self.reg[7]
        self.mem[sp & 0xFF] = mask8(self.reg[r])
        self.reg[7] = mask8(sp - 1)

    def i_pop(self, args):
        r = reg_index(args[0])
        sp = mask8(self.reg[7] + 1)
        val = self.mem[sp & 0xFF]
        if r != 0:
            self.reg[r] = val
        self.reg[7] = sp

    def i_call(self, args):
        dest = self.resolve_label_or_imm(args[0])
        ret = self.PC + 1
        sp = self.reg[7]
        self.mem[sp & 0xFF] = ret & 0xFF
        self.reg[7] = mask8(sp - 1)
        self.PC = dest

    def i_ret(self, args):
        sp = mask8(self.reg[7] + 1)
        ret = self.mem[sp & 0xFF]
        self.reg[7] = sp
        self.PC = ret

    def i_inc(self, args):
        r = reg_index(args[0])
        if r != 0:
            self.reg[r] = mask8(self.reg[r] + 1)
            self.update_flags8(self.reg[r])

    def i_dec(self, args):
        r = reg_index(args[0])
        if r != 0:
            self.reg[r] = mask8(self.reg[r] - 1)
            self.update_flags8(self.reg[r])

    def i_print(self, args):
        tok = args[0]
        if is_reg(tok):
            print(self.reg[reg_index(tok)])
        else:
            s = tok
            if s.startswith('"') and s.endswith('"'):
                print(s[1:-1])
            else:
                print(self.resolve_label_or_imm(tok))

    def i_in(self, args):
        r = reg_index(args[0])
        v = input()
        try:
            val = int(v, 0)
        except:
            val = ord(v[0]) if v else 0
        if r != 0:
            self.reg[r] = mask8(val)
            self.update_flags8(self.reg[r])

    def i_out(self, args):
        tok = args[0]
        if is_reg(tok):
            print(self.reg[reg_index(tok)])
        else:
            print(self.resolve_label_or_imm(tok))

    def i_putc(self, args):
        tok = args[0]
        if is_reg(tok):
            print(self.reg[reg_index(tok)], end='')
        else:
            if tok.startswith('"') and tok.endswith('"'):
                print(tok[1:-1], end='')
            else:
                print(self.resolve_label_or_imm(tok), end='')

    # --- 16-bit instructions ---
    def i_load16(self, args):
        r = reg_index(args[0])
        imm = parse_num(args[1], self.labels) & 0xFFFF
        self.set_pair(r, imm)
        self.update_flags16(self.get_pair(r))

    def i_store16(self, args):
        r = reg_index(args[0])
        addr_tok = args[1]
        if is_reg(addr_tok):
            addr = self.reg[reg_index(addr_tok)] & 0xFF
        else:
            addr = parse_num(addr_tok, self.labels) & 0xFF
        val = self.get_pair(r)
        self.mem[addr & 0xFF] = val & 0xFF
        self.mem[(addr + 1) & 0xFF] = (val >> 8) & 0xFF

    def i_loadm16(self, args):
        r = reg_index(args[0])
        addr_tok = args[1]
        if is_reg(addr_tok):
            addr = self.reg[reg_index(addr_tok)] & 0xFF
        else:
            addr = parse_num(addr_tok, self.labels) & 0xFF
        lo = self.mem[addr & 0xFF]
        hi = self.mem[(addr + 1) & 0xFF]
        self.set_pair(r, lo | (hi << 8))
        self.update_flags16(self.get_pair(r))

    def i_add16(self, args):
        r = reg_index(args[0])
        tok = args[1]
        if is_reg(tok):
            val = self.reg[reg_index(tok)] & 0xFFFF
        else:
            val = parse_num(tok, self.labels) & 0xFFFF
        res = (self.get_pair(r) + val) & 0xFFFF
        carry = (self.get_pair(r) + val) > 0xFFFF
        self.set_pair(r, res)
        self.update_flags16(res, carry)

    def i_sub16(self, args):
        r = reg_index(args[0])
        tok = args[1]
        if is_reg(tok):
            val = self.reg[reg_index(tok)] & 0xFFFF
        else:
            val = parse_num(tok, self.labels) & 0xFFFF
        borrow = self.get_pair(r) < val
        res = (self.get_pair(r) - val) & 0xFFFF
        self.set_pair(r, res)
        self.update_flags16(res, borrow)

    def i_imul16(self, args):
        r = reg_index(args[0])
        tok = args[1]
        if is_reg(tok):
            val = self.reg[reg_index(tok)] & 0xFFFF
        else:
            val = parse_num(tok, self.labels) & 0xFFFF
        prod = sign16(self.get_pair(r)) * sign16(val)
        self.set_pair(r, mask16(prod))
        self.update_flags16(mask16(prod))

    def i_idiv16(self, args):
        r = reg_index(args[0])
        tok = args[1]
        if is_reg(tok):
            val = self.reg[reg_index(tok)] & 0xFFFF
        else:
            val = parse_num(tok, self.labels) & 0xFFFF
        if val == 0:
            raise ZeroDivisionError("Division by zero")
        q = int(sign16(self.get_pair(r)) // sign16(val))
        self.set_pair(r, mask16(q))
        self.update_flags16(mask16(q))

    # --- step/run ---
    def step(self):
        if self.halted or self.PC >= len(self.program):
            return False
        instr, args = self.program[self.PC]
        if self.trace:
            print(f"[PC={self.PC:03}] {instr} {' '.join(args)}")
        handler = self.handlers.get(instr)
        self.PC += 1
        if handler is None:
            raise ValueError(f"Unknown instruction at PC {self.PC-1}: {instr}")
        handler(args)
        return True

    def run(self):
        while self.step():
            pass

# ------ main ------
def main():
    if len(sys.argv) < 2:
        print("Usage: python rcpu_final.py program.asm")
        return
    fname = sys.argv[1]
    program, labels = parse_asm_file(fname)
    cpu = RCPU(program, labels, trace=True)
    cpu.run()

if __name__ == '__main__':
    main()