examples = [
    ("а", 23, 5, 5, 7),
    ("б", 19, 2, 5, 7),
    ("в", 23, 7, 3, 4),
    ("г", 17, 3, 10, 5),
]

for label, modulus, base, secret_a, secret_b in examples:
    public_a = pow(base, secret_a, modulus)
    public_b = pow(base, secret_b, modulus)
    shared_a = pow(public_b, secret_a, modulus)
    shared_b = pow(public_a, secret_b, modulus)

    assert shared_a == shared_b
    print(f"{label}) p = {modulus}, a = {base}, X_A = {secret_a}, X_B = {secret_b}")
    print(f"Y_A = {base}^{secret_a} mod {modulus} = {public_a}")
    print(f"Y_B = {base}^{secret_b} mod {modulus} = {public_b}")
    print(f"Z_A = {public_b}^{secret_a} mod {modulus} = {shared_a}")
    print(f"Z_B = {public_a}^{secret_b} mod {modulus} = {shared_b}")
    print()
