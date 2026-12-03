"""Check closed-factor minima directly from the definition for n <= 100."""
from functools import lru_cache


@lru_cache(maxsize=None)
def is_closed(word):
    if len(word) <= 1:
        return True
    for border_length in range(1, len(word)):
        border = word[:border_length]
        if word.endswith(border) and word.find(border, 1) == len(word) - border_length:
            return True
    return False


def closed_factor_count(word):
    factors = {word[i:j] for j in range(1, len(word) + 1) for i in range(j)}
    return 1 + sum(map(is_closed, factors))  # Include the empty word.


def expected_minimum(n, lengths):
    small = (1, 2, 3, 4, 5, 6, 9, 10, 13, 15, 17, 22, 24)
    if n < len(small):
        return small[n]
    k = max(k for k in range(5, len(lengths) - 1) if lengths[k] <= n)
    a = n - lengths[k]
    A, B = lengths[k - 4], lengths[k - 3]
    C, D = A + B, A + 2 * B
    base = 1 + B * (2 * A + B + 2)
    if a <= A - 2:
        return base + A * a - 2 * (B - A)
    if a <= B - 2:
        return base + C * a - A * (B - 2)
    if a <= 2 * B - 2:
        return base + B * a
    if a <= D - 2:
        return base + B * (2 * B - 2) + D * (a - 2 * B + 2)
    return base + C * (D - 1) - A * B + A


def main():
    words = ["a", "ab"]
    for _ in range(2, 15):
        words.append(words[-1] + words[-2])
    lengths = list(map(len, words))
    prefix = words[-1]
    bound = 100
    special = {
        lengths[k] + 2 * lengths[k - 3] - 2: words[k - 3] + words[k] + words[k - 3][:-2]
        for k in range(5, len(words))
        if lengths[k] + 2 * lengths[k - 3] - 2 <= bound
    }
    total = 0
    for n in range(bound + 1):
        factors = {prefix[i:i+n] for i in range(len(prefix) - n + 1)}
        # The Fibonacci word has Sturmian factor complexity n+1. This verifies
        # that the finite prefix contains every factor of the length checked.
        if len(factors) != n + 1:
            raise SystemExit(f"Incomplete enumeration at length {n}: {len(factors)} factors")
        total += len(factors)
        counts = {word: closed_factor_count(word) for word in factors}
        actual = min(counts.values())
        expected = expected_minimum(n, lengths)
        if actual != expected:
            raise SystemExit(f"n={n}: expected {expected}, found {actual}")
        if n in special:
            minimizers = {word for word, count in counts.items() if count == actual}
            if minimizers != {special[n]}:
                raise SystemExit(f"n={n}: wrong set of minimizers")
            print(f"n={n}: unique minimum {actual}")
    print(f"Checked {total:,} factors at lengths 0 through {bound}.")


if __name__ == "__main__":
    main()
