from __future__ import annotations
from typing import List
import random

def merge_sort(arr: List[int]) -> List[int]:
    """Merge Sort: returns a new sorted list (not in-place - requires significant additional memory)."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return _merge(left, right)

def _merge(left: List[int], right: List[int]) -> List[int]:
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # append remaining
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(arr: List[int]) -> None:
    """Quick Sort: sorting with randomized pivot(in-place - sorts data within the original memory space.)"""
    _quick_sort(arr, 0, len(arr) - 1)

def _quick_sort(arr: List[int], low: int, high: int) -> None:
    if low < high:
        p = _partition_random_pivot(arr, low, high)
        _quick_sort(arr, low, p - 1)
        _quick_sort(arr, p + 1, high)

def _partition_random_pivot(arr: List[int], low: int, high: int) -> int:
    # Random pivot to reduce worst-case behavior on pre sorted inputs
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    return _partition_lomuto(arr, low, high)

def _partition_lomuto(arr: List[int], low: int, high: int) -> int:
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
