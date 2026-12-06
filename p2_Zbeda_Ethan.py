from functools import reduce
from itertools import filterfalse, islice

from p1_Zbeda_Ethan import rnd_gen


def gen_rndtup(m):
    if m <= 0:
        raise ValueError("m must be positive")
    numbers = rnd_gen(1, -1)
    while True:
        a = next(numbers) % m
        b = next(numbers) % m
        yield min(a, b), max(a, b)


def main():
    print("a) First 8 ordered pairs below 10")
    print(*islice(gen_rndtup(10), 8))

    print("b) First 8 ordered pairs with a sum of at least 6")
    pairs = filterfalse(lambda pair: sum(pair) < 6, gen_rndtup(10))
    print(*islice(pairs, 8))

    print("c) First 8 ordered pairs from two seeds, between 0 and 100")
    first = (number % 101 for number in rnd_gen(1, -1))
    second = (number % 101 for number in rnd_gen(2, -1))
    ordered_pairs = ((a, b) for a, b in zip(first, second) if a <= b)
    for pair in islice(ordered_pairs, 8):
        print(pair, end=" ")
    print()

    print("d) First 10 multiples of 13 between 0 and 100")
    bounded = map(lambda number: number % 101, rnd_gen(1, -1))
    multiples = filter(lambda number: number % 13 == 0, bounded)
    print(*islice(multiples, 10))

    print("e) Component-wise sum of 10 ordered pairs with a sum of at least 5")
    qualifying = filter(lambda pair: sum(pair) >= 5, gen_rndtup(10))
    total = reduce(
        lambda left, right: tuple(map(lambda a, b: a + b, left, right)),
        islice(qualifying, 10),
        (0, 0),
    )
    print(total)


if __name__ == "__main__":
    main()
