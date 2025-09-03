import random

# ------------------------- #
# --- Sorting Functions ---
# ------------------------- #

def bogoSort(digits):
    """Randomly shuffle until sorted (inefficient)."""
    target = "".join(sorted(digits))
    digits = list(digits)
    while True:
        random.shuffle(digits)
        attempt = "".join(digits)
        print(f"> {attempt}")
        if attempt == target:
            print(f"Sorted (by Bogo/Random Sort) - {attempt}")
            return attempt


def stalinSort(digits):
    """Keep only digits that are non-decreasing."""
    result = [digits[0]]
    for d in digits[1:]:
        if d >= result[-1]:
            result.append(d)
    sorted_str = "".join(result)
    print(f"Sorted (by Stalin/Trump Sort): {sorted_str}")
    return sorted_str


def bubbleSort(digits):
    """Classic bubble sort."""
    arr = list(digits)
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
        print("Pass:", "".join(arr))
    result = "".join(arr)
    print(f"Sorted (by Bubble Sort) - {result}")
    return result


def selectionSort(digits):
    """Classic selection sort."""
    arr = list(digits)
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        print("Step:", "".join(arr))
    result = "".join(arr)
    print(f"Sorted (by Selection Sort) - {result}")
    return result


def insertionSort(digits):
    """Classic insertion sort."""
    arr = list(digits)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
        print("Step:", "".join(arr))
    result = "".join(arr)
    print(f"Sorted (by Insertion Sort) - {result}")
    return result


def mergeSort(digits):
    """Classic merge sort."""
    def merge(arr):
        if len(arr) > 1:
            mid = len(arr)//2
            L = arr[:mid]
            R = arr[mid:]

            merge(L)
            merge(R)

            i = j = k = 0
            while i < len(L) and j < len(R):
                if L[i] < R[j]:
                    arr[k] = L[i]
                    i += 1
                else:
                    arr[k] = R[j]
                    j += 1
                k += 1
            while i < len(L):
                arr[k] = L[i]
                i += 1
                k += 1
            while j < len(R):
                arr[k] = R[j]
                j += 1
                k += 1
    arr = list(digits)
    merge(arr)
    result = "".join(arr)
    print(f"Sorted (by Merge Sort) - {result}")
    return result

# -------------------- #
# --- Main Program --- #
# -------------------- #
while True:
    print("---------------------------")
    print("Select an algorithm")
    print("(1) Bogo/Random Sort")
    print("(2) Stalin/Trump Sort")
    print("(3) Bubble Sort")
    print("(4) Selection Sort")
    print("(5) Insertion Sort")
    print("(6) Merge Sort")

    algorithm = input("Input: ")
    number = input("Enter a number: ")
    print("---------------------------")

    if algorithm == "1":
        bogoSort(number)
    elif algorithm == "2":
        stalinSort(number)
    elif algorithm == "3":
        bubbleSort(number)
    elif algorithm == "4":
        selectionSort(number)
    elif algorithm == "5":
        insertionSort(number)
    elif algorithm == "6":
        mergeSort(number)
    else:
        print("Invalid choice.")
