examples = [(21, 12), (30, 12), (24, 40), (96, 16)]

for index, (first, second) in enumerate(examples, start=1):
    previous = (first, 1, 0)
    current = (second, 0, 1)
    if first < second:
        previous, current = current, previous

    print(f"{index}) {first}x + {second}y = gcd({first}, {second})")
    print(f"Initial (r, x, y) rows: {previous}, {current}")

    while current[0] != 0:
        quotient, remainder = divmod(previous[0], current[0])
        next_row = (
            remainder,
            previous[1] - quotient * current[1],
            previous[2] - quotient * current[2],
        )
        print(f"q = {quotient}, (r, x, y) = {next_row}")
        previous, current = current, next_row

    gcd_value, x, y = previous
    print(f"x = {x}, y = {y}")
    print(f"{first} * ({x}) + {second} * ({y}) = {gcd_value}")
