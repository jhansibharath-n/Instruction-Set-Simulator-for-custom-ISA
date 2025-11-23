# CPU Simulator Project

This project contains a CPU Instruction Set Simulator (ISS) written in Python that can execute assembly programs.

## Files in the Project

- `rcpu_final.py` - Main Python simulator/interpreter
- `adding.asm` - Simple addition program
- `fibonacci.asm` - Fibonacci sequence generator
- `int_to_binary.asm` - Integer to binary converter
- `program.asm` - Another fibonacci implementation

## Errors Fixed

1. **fibonacci.asm**: Fixed unsupported indexed addressing syntax `300(R3)` by computing the address explicitly using registers
2. **int_to_binary.asm**: Added missing commas in multiple instructions (LOAD, MOV, AND, CMP)
3. **rcpu_final.py**: Enhanced `STORE` and `LOADM` instructions to support register-based addressing

## How to Run in VSCode

### Prerequisites
- Python 3.x installed on your system
- VSCode installed

### Step-by-Step Process

1. **Open the Project in VSCode**
   - Open VSCode
   - Go to `File` → `Open Folder`
   - Navigate to `C:\Users\Asus\Downloads\coa project`
   - Click "Select Folder"

2. **Open the Terminal in VSCode**
   - Press `` Ctrl + ` `` (backtick) or
   - Go to `Terminal` → `New Terminal`
   - This will open a PowerShell terminal at the project directory

3. **Run a Sample Program**
   
   **Option A: Run adding.asm**
   ```
   python rcpu_final.py adding.asm
   ```
   This program will prompt you to enter two numbers, then display their sum.

   **Option B: Run fibonacci.asm**
   ```
   python rcpu_final.py fibonacci.asm
   ```
   This program generates the first 10 Fibonacci numbers and stores them in memory.

   **Option C: Run int_to_binary.asm**
   ```
   python rcpu_final.py int_to_binary.asm
   ```
   This program prompts for an integer and prints its binary representation.

   **Option D: Run program.asm**
   ```
   python rcpu_final.py program.asm
   ```
   Another Fibonacci sequence implementation.

4. **Understanding the Output**
   - The simulator runs in trace mode by default
   - Each instruction execution is printed with the program counter (PC)
   - Register values and memory operations are shown
   - When the program halts, `[HALT]` is displayed

### Running with Python Extension (Optional)

1. **Install Python Extension** (if not already installed)
   - Press `Ctrl + Shift + X` to open Extensions
   - Search for "Python" by Microsoft
   - Click "Install"

2. **Run Python File Directly**
   - Right-click on `rcpu_final.py`
   - Select "Run Python File in Terminal"
   - Note: You'll need to provide the assembly file as an argument manually

3. **Create a Launch Configuration** (for debugging)
   - Press `F5` or go to `Run` → `Add Configuration`
   - Select "Python File"
   - Edit `.vscode/launch.json` to add:
   ```json
   {
       "version": "0.2.0",
       "configurations": [
           {
               "name": "Python: Current File",
               "type": "python",
               "request": "launch",
               "program": "${file}",
               "console": "integratedTerminal",
               "args": ["adding.asm"]
           }
       ]
   }
   ```

### Troubleshooting

- **"python: command not found"**: Make sure Python is installed and added to PATH. Try `python3` instead of `python`.
- **"No such file or directory"**: Make sure you're in the correct directory. Use `cd "C:\Users\Asus\Downloads\coa project"` in the terminal.
- **Syntax errors**: All syntax errors in the assembly files have been fixed. If you encounter any, check that you're using the latest version of the files.

### Program Examples

**adding.asm** - Interactive addition:
- Prompts for two numbers
- Adds them
- Displays result

**fibonacci.asm** - Stores first 10 Fibonacci numbers at memory addresses 300-309

**int_to_binary.asm** - Converts input integer to binary representation

**program.asm** - Stores first 10 Fibonacci numbers at memory addresses 100-109

## Notes

- The simulator supports 8 registers (R0-R7)
- R0 is always 0 (read-only)
- R7 is used as the stack pointer (initialized to 0xFF)
- Memory size is 256 bytes (0x00-0xFF)
- All arithmetic operations are 8-bit with overflow handling

