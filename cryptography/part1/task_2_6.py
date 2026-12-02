examples = [(3, 13, 13), (5, 22, 11)]

for index, (base, exponent, prime) in enumerate(examples, start=1):
    period = prime - 1
    quotient, remainder = divmod(exponent, period)
    result = pow(base, remainder, prime)

    print(f"{index}) {base}^{exponent} mod {prime}")
    print(f"{base}^{period} mod {prime} = 1")
    print(f"{exponent} = {quotient} * {period} + {remainder}")
    print(f"{base}^{exponent} mod {prime} = {base}^{remainder} mod {prime} = {result}")
