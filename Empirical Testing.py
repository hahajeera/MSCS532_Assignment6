# test_selection.py
import random, time
from deterministic_selection import median_of_medians
from randomized_selection import randomized_select

def test_algorithms():
    sizes = [100, 1000, 5000, 10000]
    for n in sizes:
        arr = [random.randint(0, 100000) for _ in range(n)]
        k = n // 2

        start = time.time()
        deterministic = median_of_medians(arr, k)
        t1 = time.time() - start

        start = time.time()
        randomized = randomized_select(arr, k)
        t2 = time.time() - start

        print(f"n={n}: Deterministic={t1:.5f}s, Randomized={t2:.5f}s")

if __name__ == "__main__":
    test_algorithms()
