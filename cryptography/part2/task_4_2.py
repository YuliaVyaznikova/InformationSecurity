def split_blocks(value: int, modulus: int) -> list[int]:
    blocks = [value % modulus]
    while value >= modulus:
        value //= modulus
        blocks.append(value % modulus)
    return list(reversed(blocks))


examples = [
    ("а + б", 7, 55, 3, 27, 65, 5, 29),
    ("г + в", 30, 91, 5, 29, 77, 7, 43),
]

for label, message, modulus_a, public_a, private_a, modulus_b, public_b, private_b in examples:
    signature = pow(message, private_a, modulus_a)
    signature_blocks = split_blocks(signature, modulus_b)
    encrypted_message = pow(message, public_b, modulus_b)
    encrypted_signature = tuple(pow(block, public_b, modulus_b) for block in signature_blocks)

    received_message = pow(encrypted_message, private_b, modulus_b)
    received_blocks = [pow(block, private_b, modulus_b) for block in encrypted_signature]
    received_signature = 0
    for block in received_blocks:
        received_signature = received_signature * modulus_b + block

    checked_message = pow(received_signature, public_a, modulus_a)
    signature_valid = checked_message == received_message

    print(f"{label}) N_A = {modulus_a}, e_A = {public_a}, d_A = {private_a}")
    print(f"N_B = {modulus_b}, e_B = {public_b}, d_B = {private_b}, m = {message}")
    print("Шаг 1. A подписывает сообщение своим секретным ключом.")
    print(f"S = m^d_A mod N_A = {message}^{private_a} mod {modulus_a} = {signature}")
    if len(signature_blocks) > 1:
        print(f"S = {signature} >= N_B = {modulus_b}. Разбиваем подпись на блоки по основанию {modulus_b}.")
        terms = " + ".join(
            f"{block} * {modulus_b}^{power}"
            for power, block in enumerate(reversed(signature_blocks))
        )
        print(f"S = {terms} = {signature}")
    print(f"Блоки подписи S: {signature_blocks}")
    print("Шаг 2. A шифрует сообщение и блоки подписи открытым ключом B.")
    print(f"C_m = {message}^{public_b} mod {modulus_b} = {encrypted_message}")
    for index, (block, ciphertext) in enumerate(zip(signature_blocks, encrypted_signature), start=1):
        print(f"C_S[{index}] = {block}^{public_b} mod {modulus_b} = {ciphertext}")
    print(f"A отправляет пару (C_m, C_S) = ({encrypted_message}, {encrypted_signature}).")
    print("Шаг 3. B расшифровывает сообщение и блоки подписи своим секретным ключом.")
    print(f"m_B = {encrypted_message}^{private_b} mod {modulus_b} = {received_message}")
    for index, (ciphertext, block) in enumerate(zip(encrypted_signature, received_blocks), start=1):
        print(f"S_B[{index}] = {ciphertext}^{private_b} mod {modulus_b} = {block}")
    print(f"Восстановленная подпись S_B = {received_signature}")
    print("Шаг 4. B проверяет подпись открытым ключом A.")
    print(f"m_check = {received_signature}^{public_a} mod {modulus_a} = {checked_message}")
    if signature_valid:
        print(f"m_check = m_B = {received_message}. Подпись верна.")
    else:
        print(f"m_check = {checked_message}, m_B = {received_message}. Подпись отклонена.")
    print()
