def prime_sieve(n: int) -> list[bool]:
    is_prime = [True for _ in range(n+1)]
    is_prime[0] = is_prime[1] = False
    i = 2
    while i * i <= n:
        if is_prime[i]:
            j = i * i
        while j <= n:
            is_prime[j] = False
            j += i
        i += 1
    is_prime[-1]=False
    return is_prime.count(True)
class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 3:
            return 0
        # print(prime_sieve(n))
        return prime_sieve(n)

