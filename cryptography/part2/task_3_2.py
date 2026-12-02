def is_prime(number: int) -> bool:
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


safe_primes = []
for modulus in range(1, 101):
    if (modulus - 1) % 2 != 0:
        continue

    prime_divisor = (modulus - 1) // 2
    if is_prime(modulus) and is_prime(prime_divisor):
        safe_primes.append((modulus, prime_divisor))

print("Модуль рекомендуется выбирать в виде p = 2q + 1, где p и q - простые числа.")
print("Тогда p - 1 = 2q содержит большой простой множитель q.")
print("Проверяем простоту p и q = (p - 1) / 2 для всех p от 1 до 100:")
print()
for modulus, prime_divisor in safe_primes:
    print(f"p = {modulus}, q = {prime_divisor}: 2 * {prime_divisor} + 1 = {modulus}")

values = ", ".join(str(modulus) for modulus, _ in safe_primes)
print()
print(f"Подходящие числа p: {values}")
