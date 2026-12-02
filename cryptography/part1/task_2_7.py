from math import gcd, prod


examples = [
    (3, 9, 20, (2, 5)),
    (2, 14, 21, (3, 7)),
    (2, 107, 159, (3, 53)),
    (3, 25, 52, (2, 13)),
]

for index, (base, exponent, modulus, prime_divisors) in enumerate(examples, start=1):
    phi = modulus * prod(prime - 1 for prime in prime_divisors) // prod(prime_divisors)
    quotient, remainder = divmod(exponent, phi)
    result = pow(base, remainder, modulus)

    print(f"{index}) {base}^{exponent} mod {modulus}")
    print(f"gcd({base}, {modulus}) = {gcd(base, modulus)}, phi({modulus}) = {phi}")
    print(f"{base}^{phi} mod {modulus} = 1")
    print(f"{exponent} = {quotient} * {phi} + {remainder}")
    print(f"{base}^{exponent} mod {modulus} = {base}^{remainder} mod {modulus} = {result}")
