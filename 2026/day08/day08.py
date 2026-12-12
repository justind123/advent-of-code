from math import isqrt
from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'

def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def part1():
    lines = read_lines(INPUT)

    seed = lines[0].split(' ')[1]
    passwordStart = int(lines[1].split(' ')[-1])
    passwordLen = int(lines[2].split(' ')[-1])

    password = seed
    N = 0
    while len(password) <= passwordStart + passwordLen:
        slice = password[N:N+N+1][::-1]
        password += slice
        N += 1

    print(password[passwordStart-1 : passwordStart-1 + passwordLen])


def letter_at(seed, p):
    """Return the 1-based p-th letter of the extended string without building it."""
    L0 = len(seed)
    while p > L0:
        # smallest step k with L0 + k(k+1)/2 >= p
        k = (isqrt(8 * (p - L0)) - 1) // 2
        while L0 + k * (k + 1) // 2 < p:
            k += 1
        j = p - (L0 + (k - 1) * k // 2)  # p is the j-th letter appended in step k
        p = 2 * k - j                    # step k appended positions k..2k-1 reversed
    return seed[p - 1]


def part2():
    lines = read_lines(INPUT)

    seed = lines[0].split(' ')[1]
    passwordStart = int(lines[1].split(' ')[-1]) + 100000000000000
    passwordLen = int(lines[2].split(' ')[-1])

    print(''.join(letter_at(seed, p) for p in range(passwordStart, passwordStart + passwordLen)))

def main():
    part1()
    part2()

if __name__ == '__main__':
    main()