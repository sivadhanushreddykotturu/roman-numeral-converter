"""Convert between integers and Roman numerals."""
import sys

VALUES = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
          (90, "XC"), (50, "L"), (40, "XL"), (10, "X"),
          (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def to_roman(num):
    if not 0 < num < 4000:
        raise ValueError("number must be 1-3999")
    out = []
    for value, sym in VALUES:
        while num >= value:
            out.append(sym)
            num -= value
    return "".join(out)


def from_roman(s):
    s = s.upper()
    table = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total, prev = 0, 0
    for ch in reversed(s):
        cur = table[ch]
        total += cur if cur >= prev else -cur
        prev = cur
    return total


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python roman.py <number|numeral>")
    elif sys.argv[1].isdigit():
        print(to_roman(int(sys.argv[1])))
    else:
        print(from_roman(sys.argv[1]))
