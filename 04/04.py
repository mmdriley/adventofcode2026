with open('04.txt') as f:
    barcodes = [l.strip() for l in f if l.strip()]

def try_barcode_length_n(barcode: str, l: int) -> bool:
    if l <= 0:
        return False

    for i in range(l):
        firstch = '?'
        for j in range(i, len(barcode), l):
            currentch = barcode[j]
            if currentch == '?':
                pass
            elif firstch == '?':
                firstch = currentch
            elif firstch == currentch:
                pass
            else:
                return False
    return True

def min_barcode_length(barcode: str) -> int:
    for i in range(len(barcode)):
        if try_barcode_length_n(barcode, i + 1):
            return i + 1
    assert False  # len(barcode) should have worked

# part 1

total_instructions = 0

for b in barcodes:
    total_instructions += min_barcode_length(b)

print(total_instructions)

# part 2

megabarcode = ''.join(barcodes)
print(min_barcode_length(megabarcode))
