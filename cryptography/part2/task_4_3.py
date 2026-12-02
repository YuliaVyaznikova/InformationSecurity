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


def modular_inverse(base: int, modulus: int) -> int:
    previous_r, current_r = base, modulus
    previous_x, current_x = 1, 0

    while current_r != 0:
        quotient, remainder = divmod(previous_r, current_r)
        previous_r, current_r = current_r, remainder
        previous_x, current_x = current_x, previous_x - quotient * current_x

    assert previous_r == 1
    return previous_x % modulus


modulus = 187
public_exponent = 3
encrypted_message = 100

prime_p, prime_q = prime_factors(modulus)
phi = (prime_p - 1) * (prime_q - 1)
private_exponent = modular_inverse(public_exponent, phi)
product = public_exponent * private_exponent
quotient, remainder = divmod(product, phi)
decrypted_message = pow(encrypted_message, private_exponent, modulus)
encrypted_check = pow(decrypted_message, public_exponent, modulus)

assert remainder == 1
assert encrypted_check == encrypted_message

print(f"Дано: N = {modulus}, e = {public_exponent}, зашифрованное сообщение m = {encrypted_message}")
print("Исходное сообщение обозначим через M")
print(f"N = {modulus} = {prime_p} * {prime_q}")
print(f"phi(N) = ({prime_p} - 1) * ({prime_q} - 1) = {phi}")
print(f"d = e^(-1) mod phi(N) = {public_exponent}^(-1) mod {phi} = {private_exponent}")
print(f"{public_exponent} * {private_exponent} = {product} = {quotient} * {phi} + {remainder}")
print(f"Секретный ключ восстановлен: d = {private_exponent}")
print(f"M = m^d mod N = {encrypted_message}^{private_exponent} mod {modulus} = {decrypted_message}")
print(f"Проверка: M^e mod N = {decrypted_message}^{public_exponent} mod {modulus} = {encrypted_check} = m")
print(f"Исходное сообщение: M = {decrypted_message}")
