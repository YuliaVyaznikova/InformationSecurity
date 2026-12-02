from math import gcd


numbers = [14, 20]
for index, number in enumerate(numbers, start=1):
    coprime_numbers = [value for value in range(1, number) if gcd(value, number) == 1]
    values = ", ".join(str(value) for value in coprime_numbers)
    print(f"{index}) phi({number}) = {len(coprime_numbers)} ({values})")
