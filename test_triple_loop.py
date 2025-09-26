def count_ops_reference(n: int) -> int:
    import math
    m = int(math.isqrt(n))
    total = 0
    for j in range(1, m + 1):
        total += j * (n - j*j + 1)
    return total

def triple_loop_sum(n: int) -> int:
    Sum = 0
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            j2 = j * j
            if j2 > n:
                break
            for k in range(j2, n + 1):
                Sum += 1
    return Sum

def test_counts_match_small():
    for n in range(1, 400, 17):
        assert triple_loop_sum(n) == count_ops_reference(n)
