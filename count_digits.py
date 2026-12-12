def count_digits(num) -> int:
    if num < 10:
        return 1

    return 1 + count_digits(num // 10)


print(count_digits(4821))