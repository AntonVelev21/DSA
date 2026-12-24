def count_down(n):
    if n <= 1:
        return n

    print(n)
    return count_down(n - 1)


def count_up(n):
    if n == 1:
        return


    count_down(n - 1)

print(count_up(3))