examples = [(21, 12), (30, 12), (24, 40), (33, 16)]

for index, (first, second) in enumerate(examples, start=1):
    dividend, divisor = sorted((first, second), reverse=True)
    print(f"{index}) gcd({first}, {second})")

    while divisor != 0:
        quotient, remainder = divmod(dividend, divisor)
        print(f"{dividend} = {divisor} * {quotient} + {remainder}")
        dividend, divisor = divisor, remainder

    print(f"gcd({first}, {second}) = {dividend}")
