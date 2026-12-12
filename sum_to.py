def sum_to(n) -> int:
    if n <= 1:
        return n

    return n + sum_to(n - 1)


print(sum_to(0))