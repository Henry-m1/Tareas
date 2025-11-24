import time

def is_prime_naive(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def main(limit=100000):
    start = time.time()
    primes = []
    for n in range(1, limit+1):
        if is_prime_naive(n):
            primes.append(n)
    end = time.time()
    print(f"Primos encontrados: {len(primes)}")
    print(f"Tiempo (s) - naive: {end-start:.4f}")
    return end-start, primes

if __name__ == '__main__':
    main()
