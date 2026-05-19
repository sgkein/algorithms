def insertion_sort(arr: list) -> list:
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

import os 

def main():
    line = input("Enter numbers array to sort (separated by space)")
    arr = [int(x) for x in line.split()]
    print(insertion_sort(arr))

if __name__ == "__main__":
    main()