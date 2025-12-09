import struct

def verify_traps():
    print("--- Question 6 Verification ---")
    # 1. Hex conversion of 57616
    val = 57616
    print(f"Decimal: {val}")
    print(f"Hex:     {hex(val)}")
    print(f"Output part 1: H{val:x}")

    # 2. Little Endian String interpretation
    # i = 0x00646c72
    i = 0x00646c72
    # Pack as 4 bytes, Little Endian (<I)
    bytes_le = struct.pack('<I', i)
    print(f"\nInteger i: {hex(i)}")
    print(f"Bytes (Little Endian): {bytes_le}")
    try:
        string_le = bytes_le.decode('ascii')
        print(f"String output: {string_le}")
    except:
        print("String output: (non-printable)")

    print(f"\nFull Output: H{val:x} Wo{string_le}")

    print("\n--- Question 7 Verification ---")
    # 3. Big Endian
    # We want the string "rld" (plus null terminator)
    target_str = "rld\x00"
    target_bytes = target_str.encode('ascii')
    # Unpack as 4 bytes, Big Endian (>I)
    i_be = struct.unpack('>I', target_bytes)[0]
    print(f"Target String: {target_str}")
    print(f"Required Integer (Big Endian): {hex(i_be)}")

def generate_answers():
    print("Dang tinh toan va tao file...")
    
    # --- Tinh toan cho Cau 6 & 7 ---
    val_57616 = 57616
    hex_val = f"{val_57616:x}" # Ket qua la e110
    
    i_val = 0x00646c72
    # Little Endian packing: 72('r'), 6c('l'), 64('d'), 00('\0')
    bytes_le = struct.pack('<I', i_val)
    str_output = bytes_le.decode('ascii').replace('\x00', '')
    
    # Big Endian calculation for "rld"
    target_str = "rld\x00"
    target_bytes = target_str.encode('ascii')
    i_be = struct.unpack('>I', target_bytes)[0] # Ket qua la 0x726c6400

    # --- Noi dung file tra loi ---
    content = f"""1. Which registers contain arguments to functions?
Arguments are passed in registers a0 through a7.
In the call printf("%d %d\\n", f(8)+1, 13):
- a0 holds the pointer to the format string.
- a1 holds the value 12 (result of f(8)+1).
- a2 holds the value 13.

2. Where is the call to function f in the assembly code for main?
There is no call instruction (jal/jalr) for f. The compiler has inlined the function f (and g) and calculated the result (12) at compile time.

3. Where is the call to function g?
There is no call instruction for g. It is also inlined.

4. At what address is the function printf located?
[CHECK YOUR call.asm] Look for the line "<printf>:". It is usually around address 0x600 (e.g., 0x0000000000000628).

5. What value is in the register ra just after the jalr to printf in main?
[CHECK YOUR call.asm] It is the address of the instruction immediately following the "auipc/jalr" pair for printf.
For example, if jalr is at 0x34, ra will be 0x38.

6. Run the following code... What is the output?
H{hex_val} Wo{str_output}
(57616 in hex is {hex_val}. The integer i bytes are 72, 6c, 64, 00 which correspond to 'r', 'l', 'd', '\\0' in ASCII).

7. If RISC-V were big-endian...
Set i = {hex(i_be)}.
You do NOT need to change 57616 (values are abstract numbers, their internal representation changes but the value 57616 is constant).

8. In the following code, what is going to be printed after 'y='?
x=3 y=<garbage_value>
Explanation:
printf expects the second argument in register a2. Since we didn't provide a second argument, printf reads whatever random value happened to be in register a2 from previous computations.
"""

    # --- Ghi vao file ---
    filename = "answers-traps.txt"
    with open(filename, "w") as f:
        f.write(content)
    
    print(f"Da tao xong file: {filename}")
    print("Noi dung file nhu sau:")
    print("-" * 30)
    print(content)

if __name__ == "__main__":
    generate_answers()