def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):  # check up to the square root of n
        if n % i == 0:
            return False
    return True
