import time
import numpy as np

def sieve_numpy(limit=100000):
    if limit < 2:
        return []
    is_prime = np.ones(limit+1, dtype=bool)
    is_prime[:2] = False
    for p in range(2, int(limit**0.5)+1):
        if is_prime[p]:
            is_prime[p*p : limit+1 : p] = False
    return np.nonzero(is_prime)[0].tolist()

def main(limit=100000):
    start = time.time()
    primes = sieve_numpy(limit)
    end = time.time()
    print(f"Primos encontrados: {len(primes)}")
    print(f"Tiempo (s) - numpy sieve: {end-start:.4f}")
    return end-start, primes

if __name__ == '__main__':
    main()
