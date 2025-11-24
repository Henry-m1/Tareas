import time, math

def is_prime_sqrt(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    r = int(math.sqrt(n))
    for i in range(3, r+1, 2):
        if n % i == 0:
            return False
    return True

def main(limit=100000):
    start = time.time()
    primes = [n for n in range(1, limit+1) if is_prime_sqrt(n)]
    end = time.time()
    print(f"Primos encontrados: {len(primes)}")
    print(f"Tiempo (s) - optimizado: {end-start:.4f}")
    return end-start, primes

if __name__ == '__main__':
    main()
