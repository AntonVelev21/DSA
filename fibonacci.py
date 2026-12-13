def fib(n) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1

    return fib(n - 1) + fib(n - 2)


def f(n):
    if n <= 0: return
    print(n)
    f(n - 1)
    f(n - 1)

print(f(5))