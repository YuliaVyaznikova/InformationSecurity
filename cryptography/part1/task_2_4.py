from fractions import Fraction
from math import gcd, prod


def prime_divisors(number: int) -> list[int]:
    divisors = []
    divisor = 2

    while divisor * divisor <= number:
        if number % divisor == 0:
            divisors.append(divisor)
            while number % divisor == 0:
                number //= divisor
        divisor += 1

    if number > 1:
        divisors.append(number)

    return divisors


numbers = [14, 20, 30, 108]
for number in numbers:
    primes = prime_divisors(number)
    by_definition = sum(gcd(value, number) == 1 for value in range(1, number))
    by_formula = number * prod(1 - Fraction(1, prime) for prime in primes)
    assert by_definition == by_formula
    print(f"n={number}, primes={primes}, by definition={by_definition}, by formula={by_formula}")
