import time
import random
from min_heap import MinHeap


def test_heap_sizes():
    sizes = [10, 100, 1000, 10000]

    for n in sizes:
        arr = [random.randint(1, 1000) for _ in range(n)]

        start = time.time()
        h = MinHeap()
        h.build_heap(arr)
        build_time = time.time() - start

        start = time.time()
        h2 = MinHeap()
        for x in arr:
            h2.insert(x)
        insert_time = time.time() - start

        print(f"n={n}: Build={build_time:.6f}s, {n} Inserts={insert_time:.6f}s")


if __name__ == "__main__":
    test_heap_sizes()