def prime_factors(number: int) -> list[int]:
    factors = []
    divisor = 2

    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1

    if number > 1:
        factors.append(number)

    return factors


numbers = [108, 77, 30, 159]
for index, number in enumerate(numbers, start=1):
    product = " * ".join(str(factor) for factor in prime_factors(number))
    print(f"{index}) {number} = {product}")
