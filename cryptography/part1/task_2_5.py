def totient(number: int) -> int:
    result = number
    remaining = number
    divisor = 2

    while divisor * divisor <= remaining:
        if remaining % divisor == 0:
            result -= result // divisor
            while remaining % divisor == 0:
                remaining //= divisor
        divisor += 1

    if remaining > 1:
        result -= result // remaining

    return result


numbers = [21, 53, 77, 159]
for index, number in enumerate(numbers, start=1):
    print(f"{index}) phi({number}) = {totient(number)}")
