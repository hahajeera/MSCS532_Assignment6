import random

def randomized_partition(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quickselect(arr, low, high, k):
    if low == high:
        return arr[low]
    pi = randomized_partition(arr, low, high)
    if k == pi:
        return arr[pi]
    elif k < pi:
        return quickselect(arr, low, pi - 1, k)
    else:
        return quickselect(arr, pi + 1, high, k)

# Test
arr = [7, 2, 5, 3, 9, 1, 8]
k = 3
print(f"{k}-th smallest element (Randomized Quickselect):", quickselect(arr.copy(), 0, len(arr)-1, k-1))
