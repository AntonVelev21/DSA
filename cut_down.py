def count_down(n):
    if n == 1:
        return n

    print(n)
    return count_down(n - 1)


print(count_down(5))