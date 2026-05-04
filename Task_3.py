import timeit
import random

# --- Алгоритми сортування ---


def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst


def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# --- Тестування ---
timsort = sorted
sizes = [1000, 5000, 10000]
datasets = {
    "Random": lambda n: [random.randint(0, n) for _ in range(n)],
    "Sorted": lambda n: list(range(n)),
    "Reverse": lambda n: list(range(n, 0, -1)),
}

print(f"{'Algorithm':<18} | {'Size':<6} | {'Type':<8} | {'Time (s)':<10}")
print("-" * 50)

for size in sizes:
    for name, gen in datasets.items():
        data = gen(size)

        for algo in ["insertion_sort", "merge_sort", "timsort"]:
            # Створюємо копію даних для чистоти тесту
            setup_code = f"from __main__ import {algo}, data"
            stmt = f"{algo}(data[:])"

            # Insertion sort дуже повільний на великих даних, обмежимо його
            if algo == "insertion_sort" and size > 5000 and name != "Sorted":
                time_taken = "Too long"
            else:
                time_taken = timeit.timeit(stmt, setup=setup_code, number=3) / 3
                time_taken = f"{time_taken:.6f}"

            print(f"{algo:<18} | {size:<6} | {name:<8} | {time_taken}")
