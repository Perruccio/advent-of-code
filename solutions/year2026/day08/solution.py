from aoc.all import *


def get_input(file):
    raw = aoc.read_input(2026, 8, file)
    res = [line.split(": ")[1] for line in aoc.parse.as_lines(raw)]
    res[1] = int(res[1])
    res[2] = int(res[2])
    return res


@aoc.pretty_solution(1)
def part1(data):
    seed, start, length = data
    word = list(seed)
    n = 1
    while len(word) < start + length - 1:
        word += word[n - 1 : n - 1 + n][::-1]
        n += 1
    return "".join(word[start - 1 : start - 1 + length])


@aoc.pretty_solution(2)
def part2(data):
    """
    il trucco è che se l(n) è la lunghezza totale dopo n step
    e cioè l(n) = l(0) + sum_{i=1}^n i = l(0) + n(n+1)/2
    allora vale la relazione (s è il seed esteso)
    s[l(n)-1-k] = s[n-1+k] con indice a paritre da 0
    e k in [0, n-1]
    visto che a ogni step n ricopio da l(n) - (n-1) a l(n) inclusi
    la stringa in [n-1, n-1+n). quindi per generico punto i per trovare
    n_i e k_i tali che i=l(n_i) -1 - k_i.
    trovo prima n_i sapendo che dev'essere il min che ha seed abbastanza lungo e poi calcolo k
    """
    seed, start, length = data
    start += 100000000000000
    l0 = len(seed)

    def psw(i):
        while 0 <= (m := i - l0):
            # l(n) length of psw after n steps, l(n) = l(0) + n(n+1)/2
            # the equation is:
            # psw[l(n)] = psw[n] (for indexes starting from 1)
            # psw[l(n) - 1] = psw[n-1] (for indexes starting from 0)
            # which holds only for last character after n step. we can add an offset
            # psw[l(n) - 1 -k] = psw[n-1+k] (recall that the string is flipped)
            # and we need to return psw[i] --> i = l(n) -1 -k
            # --> k = l(n) -1 -i
            # from i compute n (smallest n with l(n) > i)
            # and update index.
            # after unnecessary simplifications:
            n = (math.isqrt(1 + 8 * m) - 1) // 2
            i = n * (n + 5) // 2 - m
        return seed[i]

    return "".join(psw(i) for i in range(start - 1, start - 1 + length))


def main():
    data = get_input("input.txt")
    part1(data)
    part2(data)


def test():
    data = get_input("input.txt")
    assert part1(data) == "vvbgdvckbqrdkvcq"
    assert part2(data) == "cqrkdgbvdgbvcqqb"
    print("Test OK")


if __name__ == "__main__":
    test()
