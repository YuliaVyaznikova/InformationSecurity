modulus = 23
base = 5
secret_a = 7
secret_b = 13

public_a = pow(base, secret_a, modulus)
public_b = pow(base, secret_b, modulus)
shared_a = pow(public_b, secret_a, modulus)
shared_b = pow(public_a, secret_b, modulus)
direct_shared_key = pow(base, secret_a * secret_b, modulus)

assert shared_a == shared_b == direct_shared_key

print("По определению открытых ключей:")
print("Y_A = a^X_A mod p")
print("Y_B = a^X_B mod p")
print()
print("Абонент A вычисляет:")
print("Z_A = Y_B^X_A mod p = (a^X_B)^X_A mod p = a^(X_B * X_A) mod p")
print()
print("Абонент B вычисляет:")
print("Z_B = Y_A^X_B mod p = (a^X_A)^X_B mod p = a^(X_A * X_B) mod p")
print()
print("Так как X_A * X_B = X_B * X_A, получаем:")
print("Z_A = a^(X_A * X_B) mod p = Z_B")
print()
print(f"Проверка для p = {modulus}, a = {base}, X_A = {secret_a}, X_B = {secret_b}:")
print(f"Y_A = {base}^{secret_a} mod {modulus} = {public_a}")
print(f"Y_B = {base}^{secret_b} mod {modulus} = {public_b}")
print(f"Z_A = {public_b}^{secret_a} mod {modulus} = {shared_a}")
print(f"Z_B = {public_a}^{secret_b} mod {modulus} = {shared_b}")
print(f"{base}^({secret_a} * {secret_b}) mod {modulus} = {direct_shared_key}")
print(f"Следовательно, Z_A = Z_B = {shared_a}.")
