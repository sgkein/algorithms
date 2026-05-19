def quicksort(arr: list) -> list:
    """
    Sorts an array using the quicksort algorithm.
    :param arr: The array to sort.
    :return: The sorted array.
    """
    if len(arr) <= 1: return arr
    pivot = arr[len(arr) // 2]
    left, middle, right = [], [], []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)
    return quicksort(left) + middle + quicksort(right)

import os

def main():
    arr = []
    line = input("Enter numbers array to sort (separated by space)")
    for num in line.split():
        arr.append(int(num))
    print(quicksort(arr))

if __name__ == "__main__":
    main()