examples = [(3, 7), (5, 8), (3, 53), (10, 7)]

for index, (base, modulus) in enumerate(examples, start=1):
    dividend, divisor = modulus, base
    dividend_coefficient, divisor_coefficient = 0, 1
    if base > modulus:
        dividend, divisor = divisor, dividend
        dividend_coefficient, divisor_coefficient = divisor_coefficient, dividend_coefficient

    print(f"{index}) {base}^(-1) mod {modulus}")

    while divisor != 0:
        quotient, remainder = divmod(dividend, divisor)
        print(f"{dividend} = {divisor} * {quotient} + {remainder}")
        remainder_coefficient = dividend_coefficient - quotient * divisor_coefficient
        dividend, divisor = divisor, remainder
        dividend_coefficient, divisor_coefficient = divisor_coefficient, remainder_coefficient

    if dividend != 1:
        print(f"gcd({base}, {modulus}) = {dividend}, no inverse")
        continue

    modulus_coefficient = (1 - base * dividend_coefficient) // modulus
    inverse = dividend_coefficient % modulus
    print(f"1 = {base} * ({dividend_coefficient}) + {modulus} * ({modulus_coefficient})")
    print(f"{base}^(-1) mod {modulus} = {inverse}")
