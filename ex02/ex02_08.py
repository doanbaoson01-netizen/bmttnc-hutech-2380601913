def chia_het_cho_5(binary):
    decimal = int(binary, 2)
    if decimal % 5 == 0:
        return True
    else: return False

strOfBinary = input("Enter strings of binary (divided by ','): ")
binaryList = strOfBinary.split(',')
so_chia_het_cho_5 = [number for number in binaryList if chia_het_cho_5(number)]

if len(so_chia_het_cho_5) > 0:
    result = ','.join(so_chia_het_cho_5)
    print("Binary numbers that fully divided by 5: ", result)
else: print("There is no binary number that fully divided by 5 in the entered strings")