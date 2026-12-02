from math import gcd


def modular_inverse(base: int, modulus: int) -> int:
    previous_r, current_r = base, modulus
    previous_x, current_x = 1, 0

    while current_r != 0:
        quotient, remainder = divmod(previous_r, current_r)
        previous_r, current_r = current_r, remainder
        previous_x, current_x = current_x, previous_x - quotient * current_x

    assert previous_r == 1
    return previous_x % modulus


examples = [
    ("а", "A", 5, 11, 3, 7),
    ("б", "B", 5, 13, 5, 20),
    ("в", "B", 7, 11, 7, 17),
    ("г", "A", 7, 13, 5, 30),
]

for label, recipient, prime_p, prime_q, public_exponent, message in examples:
    sender = "B" if recipient == "A" else "A"
    modulus = prime_p * prime_q
    phi = (prime_p - 1) * (prime_q - 1)
    private_exponent = modular_inverse(public_exponent, phi)
    product = public_exponent * private_exponent
    quotient, remainder = divmod(product, phi)
    ciphertext = pow(message, public_exponent, modulus)
    decrypted_message = pow(ciphertext, private_exponent, modulus)

    assert remainder == 1
    assert decrypted_message == message

    print(f"{label}) Параметры абонента {recipient}")
    print(f"N_{recipient} = {prime_p} * {prime_q} = {modulus}")
    print(f"phi(N_{recipient}) = ({prime_p} - 1) * ({prime_q} - 1) = {phi}")
    print(f"gcd(e_{recipient}, phi(N_{recipient})) = gcd({public_exponent}, {phi}) = {gcd(public_exponent, phi)}")
    print(f"d_{recipient} = {public_exponent}^(-1) mod {phi} = {private_exponent}")
    print(f"{public_exponent} * {private_exponent} = {product} = {quotient} * {phi} + {remainder}")
    print(f"Открытый ключ {recipient}: (e_{recipient}, N_{recipient}) = ({public_exponent}, {modulus})")
    print(f"Секретный ключ {recipient}: d_{recipient} = {private_exponent}")
    print(f"{sender} отправляет сообщение m = {message} абоненту {recipient}.")
    print(f"Шаг 1. {sender} шифрует сообщение открытым ключом {recipient}:")
    print(f"c = m^e_{recipient} mod N_{recipient} = {message}^{public_exponent} mod {modulus} = {ciphertext}")
    print(f"Шаг 2. {recipient} расшифровывает сообщение своим секретным ключом:")
    print(f"m' = c^d_{recipient} mod N_{recipient} = {ciphertext}^{private_exponent} mod {modulus} = {decrypted_message}")
    print(f"Проверка: m' = m = {message}")
    print()
