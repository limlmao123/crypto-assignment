from string import hexdigits

key = input("Enter a 64-bit key (0x...): ").strip()

if not key.lower().startswith("0x"):
    raise SystemExit("Error: start with 0x.")

digits = key[2:]
if len(digits) != 16:
    raise SystemExit("Error: enter exactly 16 hex digits after 0x.")

for digit in digits:
    if digit not in hexdigits:
        raise SystemExit("Error: use only 0-9, A-F or a-f.")

number = int(digits, 16)
bits = format(number, "064b")
print("Binary:", bits)
print("Length:", len(bits))
