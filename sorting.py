def bubble_sort(items):
    """Compare neighbours and swap them until the list is sorted."""
    data = list(items)
    n = len(data)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data


def selection_sort(items):
    """Repeatedly pick the smallest remaining item and put it in front."""
    data = list(items)
    for i in range(len(data)):
        smallest = i
        for j in range(i + 1, len(data)):
            if data[j] < data[smallest]:
                smallest = j
        data[i], data[smallest] = data[smallest], data[i]
    return data


def insertion_sort(items):
    """Take each item and slide it into the right spot among the sorted ones."""
    data = list(items)
    for i in range(1, len(data)):
        current = data[i]
        j = i - 1
        while j >= 0 and data[j] > current:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = current
    return data


def merge_sort(items):
    """Split the list in half, sort each half, then merge them."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(items):
    """Pick a pivot, then sort smaller and bigger items separately."""
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    bigger = [x for x in items if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(bigger)


if __name__ == "__main__":
    numbers = [64, 25, 12, 22, 11, 90, 25]
    print("Original      :", numbers)
    print("Bubble sort   :", bubble_sort(numbers))
    print("Selection sort:", selection_sort(numbers))
    print("Insertion sort:", insertion_sort(numbers))
    print("Merge sort    :", merge_sort(numbers))
    print("Quick sort    :", quick_sort(numbers))
    print("Built-in      :", sorted(numbers))
