MODULUS = 2 ** 32
MULTIPLIER = 22695477
INCREMENT = 1


def next_value(value):
    return (MULTIPLIER * value + INCREMENT) % MODULUS


class RndSeq:
    def __init__(self, x0, n):
        self.value = x0
        self.remaining = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.remaining == 0:
            raise StopIteration
        if self.remaining > 0:
            self.remaining -= 1
        self.value = next_value(self.value)
        return self.value


def rnd_gen(x0, n):
    value = x0
    generated = 0
    while n < 0 or generated < n:
        value = next_value(value)
        yield value
        generated += 1


def main():
    print("RndSeq with seed 2:")
    print(list(RndSeq(2, 10)))
    print("rnd_gen with seed 2:")
    print(list(rnd_gen(2, 10)))


if __name__ == "__main__":
    main()
