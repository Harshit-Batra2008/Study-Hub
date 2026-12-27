"""
Video 2, Part 5: Searching & Sorting (CampusX DSA using Python, 09:24:04 - 11:41:16)
Extracted from searching_sorting.md and verified against lecture transcript.
"""

import random
import time


# ==============================================================================
# 1. Linear Search (Repo Cell 2)
# ==============================================================================
def linear_search(arr, item):
    for i in range(len(arr)):
        if arr[i] == item:
            return i
    return -1


# ==============================================================================
# 2. Binary Search - Recursive (Repo Cell 5)
# ==============================================================================
def binary_search(arr, low, high, item):
    if low <= high:
        mid = (low + high) // 2

        if arr[mid] == item:
            return mid
        elif arr[mid] > item:
            return binary_search(arr, low, mid - 1, item)
        else:
            return binary_search(arr, mid + 1, high, item)
    else:
        return -1


# ==============================================================================
# 3. Helper & Monkey Sort / Bogo Sort (Repo Cells 7, 10)
# ==============================================================================
def is_sorted(arr):
    sorted = True  # Note: shadows built-in sorted() locally in original repo
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            sorted = False
    return sorted


def monkey_sort(arr):
    """Exact repo Cell 10 code. Unbounded random shuffle with time.sleep(1)."""
    while not is_sorted(arr):
        time.sleep(1)
        random.shuffle(arr)
        print(arr)
    print(arr)


# ==============================================================================
# 4. Bubble Sort - Basic (Lecture 10:02:58) & Adaptive (Repo Cell 14)
# ==============================================================================
def bubble_sort_basic(arr):
    """Non-adaptive bubble sort shown first in lecture before adding flag."""
    for i in range(len(arr) - 1):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def bubble_sort(arr):
    """Adaptive bubble sort (Repo Cell 14)."""
    for i in range(len(arr) - 1):
        flag = 0
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                flag = 1

        if flag == 0:
            break

    return arr


# ==============================================================================
# 5. Selection Sort (Repo Cell 16)
# ==============================================================================
def selection_sort(arr):
    for i in range(len(arr) - 1):
        min = i  # Note: shadows built-in min() locally in original repo

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min]:
                min = j

        arr[i], arr[min] = arr[min], arr[i]

    return arr


# ==============================================================================
# 6. Merge Sort (Repo Cells 24, 27 + Lecture Fix 11:13:39)
# ==============================================================================
def merge_arrays(arr1, arr2):
    """Exact repo Cell 24 code. Note: '<' instead of '<=' breaks stability on equal keys."""
    i = 0
    j = 0
    new_arr = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            new_arr.append(arr1[i])
            i += 1
        else:
            new_arr.append(arr2[j])
            j += 1

    while i < len(arr1):
        new_arr.append(arr1[i])
        i += 1

    while j < len(arr2):
        new_arr.append(arr2[j])
        j += 1

    return new_arr


def merge_sort_repo_buggy(arr):
    """
    Exact repo Cell 27 code (preserved to show original bugs):
    1. Missing base case for len(arr) <= 1 (causes RecursionError on size 1).
    2. Wrong condition 'len(left) == 1 and len(right) == 1' fails for size != 2.
    3. Discards recursive return values and returns None in else branch.
    """
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    if len(left) == 1 and len(right) == 1:
        return merge_arrays(left, right)
    else:
        merge_sort_repo_buggy(left)
        merge_sort_repo_buggy(right)


def merge_sort(arr):
    """Working recursive Merge Sort shown in lecture (11:13:39 - 11:16:14)."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge_arrays(left, right)


if __name__ == "__main__":
    print("=== 1. Linear Search ===")
    arr_lin = [12, 34, 56, 1, 67, 100, 47, 99]
    print("linear_search(arr_lin, 100):", linear_search(arr_lin, 100))
    print("linear_search(arr_lin, 121):", linear_search(arr_lin, 121))

    print("\n=== 2. Binary Search ===")
    arr_bin = [12, 24, 35, 46, 57, 68, 80, 99, 100]
    print("binary_search(arr_bin, 100):", binary_search(arr_bin, 0, len(arr_bin) - 1, 100))
    print("binary_search(arr_bin, -5):", binary_search(arr_bin, 0, len(arr_bin) - 1, -5))
    # Unsorted input bug demo: 1 is at index 3, but binary_search goes left (56 > 1) and returns -1
    print("binary_search on unsorted [12, 34, 56, 1, 67] for 1:",
          binary_search([12, 34, 56, 1, 67], 0, 4, 1))

    print("\n=== 3. is_sorted & Monkey Sort ===")
    print("is_sorted([1, 2, 3, 4, 8, 6]):", is_sorted([1, 2, 3, 4, 8, 6]))
    print("is_sorted([1, 2, 3]):", is_sorted([1, 2, 3]))
    print("monkey_sort on already-sorted [1, 2, 3] (safe, 0 shuffles):")
    monkey_sort([1, 2, 3])
    print("Skipping monkey_sort on unsorted/large lists (unbounded loop + time.sleep(1)).")

    print("\n=== 4. Bubble Sort (Basic & Adaptive) ===")
    print("bubble_sort_basic([23, 12, 34, 11, 100, 56, 78]):",
          bubble_sort_basic([23, 12, 34, 11, 100, 56, 78]))
    print("bubble_sort([23, 12, 34, 11, 100, 56, 78]):",
          bubble_sort([23, 12, 34, 11, 100, 56, 78]))
    print("bubble_sort([12, 24, 45, 5, 16]):",
          bubble_sort([12, 24, 45, 5, 16]))
    print("bubble_sort already sorted [1, 2, 3, 4, 5]:",
          bubble_sort([1, 2, 3, 4, 5]))

    print("\n=== 5. Selection Sort ===")
    print("selection_sort([23, 12, 34, 11, 100, 56, 78]):",
          selection_sort([23, 12, 34, 11, 100, 56, 78]))
    print("selection_sort([8, 9, 1, 3, 7]):",
          selection_sort([8, 9, 1, 3, 7]))

    print("\n=== 6. Merge Arrays & Merge Sort ===")
    print("merge_arrays([1, 2, 6, 7, 8], [2, 3, 5]):",
          merge_arrays([1, 2, 6, 7, 8], [2, 3, 5]))
    print("merge_sort([2, 5, 1, 6, 4, 7, 9, 0]):",
          merge_sort([2, 5, 1, 6, 4, 7, 9, 0]))
    print("merge_sort([2, 1, 5, 8, 9, 6, 7, 4]):",
          merge_sort([2, 1, 5, 8, 9, 6, 7, 4]))
    print("merge_sort([]) edge case:", merge_sort([]))
    print("merge_sort([42]) edge case:", merge_sort([42]))

    print("\n=== 7. Original Repo Cell 27 Bug Demo ===")
    print("merge_sort_repo_buggy([2, 5, 1, 6, 4, 7, 9, 0]):",
          merge_sort_repo_buggy([2, 5, 1, 6, 4, 7, 9, 0]))
    try:
        merge_sort_repo_buggy([5])
    except RecursionError:
        print("merge_sort_repo_buggy([5]): raised RecursionError (no base case for len <= 1)")
