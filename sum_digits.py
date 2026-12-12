def sum_digits(num) -> int:
    if num < 10:
        return num

    return num % 10 + sum_digits(num // 10)



print(sum_digits(123))