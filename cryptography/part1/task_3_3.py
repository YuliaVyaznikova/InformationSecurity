modulus = 11
exponent = (modulus - 1) // 2
valid_bases = []

print(f"p = {modulus}, q = {exponent}")
for base in range(2, modulus - 1):
    remainder = pow(base, exponent, modulus)
    print(f"{base}^{exponent} mod {modulus} = {remainder}")
    if remainder != 1:
        valid_bases.append(base)

print(f"Valid bases: {', '.join(map(str, valid_bases))}")
