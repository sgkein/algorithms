def mergesort(arr: list) -> list:
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    return merge(left, right)

def merge(left: list, right: list) -> list:
    res = []
    i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    
    return res + left[i:] + right[j:]

import os

def main():
    line = input("Enter numbers array to sort (separated by space)")
    arr = [int(x) for x in line.split()]
    print(mergesort(arr))

if __name__ == "__main__":
    main()