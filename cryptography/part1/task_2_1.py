def modular_power(base: int, exponent: int, modulus: int) -> int:
    result = 1 % modulus
    base %= modulus

    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        base = (base * base) % modulus
        exponent //= 2

    return result


examples = [(2, 8, 10), (3, 7, 10), (7, 19, 100), (7, 57, 100)]
for number, (base, exponent, modulus) in enumerate(examples, start=1):
    result = modular_power(base, exponent, modulus)
    print(f"{number}) {base}^{exponent} mod {modulus} = {result}")
