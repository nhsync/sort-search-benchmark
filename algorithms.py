"""The five sorting algorithms and two search algorithms used in the study.

Every function is kept short on purpose, so each one can be explained in a
minute. Sorting functions return a new sorted list and leave the input alone.
"""


# ---------------------------------------------------------------- sorting

def bubble_sort(numbers):
    """Compare neighbours and swap them if they are in the wrong order.

    After each pass the largest remaining number "bubbles" to the end.
    If a full pass makes no swap, the list is sorted and we stop early.
    Time: O(n^2) worst and average, O(n) if already sorted.
    """
    items = list(numbers)
    n = len(items)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        if not swapped:
            break
    return items


def insertion_sort(numbers):
    """Take each number and insert it into the correct place on its left.

    Works like sorting playing cards in your hand.
    Time: O(n^2) worst and average, O(n) if already sorted.
    """
    items = list(numbers)
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current
    return items


def merge_sort(numbers):
    """Split the list in half, sort each half, then merge the two halves.

    Time: O(n log n) in every case. Needs O(n) extra memory.
    """
    if len(numbers) <= 1:
        return list(numbers)
    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])
    return merge(left, right)


def merge(left, right):
    """Combine two sorted lists into one sorted list."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def heap_sort(numbers):
    """Build a max-heap, then repeatedly move the largest number to the end.

    A max-heap is a tree stored in a list where every parent is larger than
    its children, so the largest number is always at position 0.
    Time: O(n log n) in every case. Needs no extra memory.
    """
    items = list(numbers)
    n = len(items)
    for start in range(n // 2 - 1, -1, -1):   # build the heap
        heapify(items, n, start)
    for end in range(n - 1, 0, -1):           # take out the largest, repeat
        items[0], items[end] = items[end], items[0]
        heapify(items, end, 0)
    return items


def heapify(items, size, parent):
    """Push items[parent] down until it is larger than both its children."""
    while True:
        largest = parent
        left = 2 * parent + 1
        right = 2 * parent + 2
        if left < size and items[left] > items[largest]:
            largest = left
        if right < size and items[right] > items[largest]:
            largest = right
        if largest == parent:
            return
        items[parent], items[largest] = items[largest], items[parent]
        parent = largest


def quick_sort(numbers):
    """Pick a pivot, move smaller numbers left and larger ones right, repeat.

    The pivot is the middle number, so sorted and reversed input split
    evenly. Recursing on the smaller part keeps the recursion depth at
    O(log n). Time: O(n log n) average, O(n^2) worst. Sorts in place.
    """
    items = list(numbers)
    quick_sort_range(items, 0, len(items) - 1)
    return items


def quick_sort_range(items, low, high):
    """Sort items[low..high] in place."""
    while low < high:
        split = partition(items, low, high)
        if split - low < high - split:          # recurse on the smaller side
            quick_sort_range(items, low, split)
            low = split + 1
        else:
            quick_sort_range(items, split + 1, high)
            high = split


def partition(items, low, high):
    """Hoare partition around the middle value. Returns the split index."""
    pivot = items[(low + high) // 2]
    i = low - 1
    j = high + 1
    while True:
        i += 1
        while items[i] < pivot:
            i += 1
        j -= 1
        while items[j] > pivot:
            j -= 1
        if i >= j:
            return j
        items[i], items[j] = items[j], items[i]


# -------------------------------------------------------------- searching

def linear_search(numbers, target):
    """Check every number from the start until the target is found.

    Works on any list. Time: O(n).
    """
    for index, value in enumerate(numbers):
        if value == target:
            return index
    return -1


def binary_search(sorted_numbers, target):
    """Look at the middle number and discard the half that cannot hold the target.

    The list must already be sorted. Time: O(log n).
    """
    low = 0
    high = len(sorted_numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if sorted_numbers[middle] == target:
            return middle
        if sorted_numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


SORTING_ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
}
