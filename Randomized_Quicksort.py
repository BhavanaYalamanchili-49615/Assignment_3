"""The implementation is an efficient sort of arrays by grouping the elements that are smaller, equal, and larger than a selected pivot with three-way partitioning. An 
improved average performance is achieved by randomly choosing a pivot in a randomized version, whereas a fixed pivot is used in a deterministic version. To optimize the memory usage, recursion is applied to the smaller partition.
"""
import random

# handling duplicates using three way partition
def partition_3way(arr, low, high):
    pivot = arr[high]  
    i = low            
    lt = low           
    gt = high          

    # scanning array and grouping elements
    while i <= gt:
        # placing smaller elements to left side
        if arr[i] < pivot:
            arr[i], arr[lt] = arr[lt], arr[i]
            i += 1
            lt += 1
        # placing larger elements to right side
        elif arr[i] > pivot:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        # keeping equal elements in middle
        else:
            i += 1

    # returning boundaries of equal elements
    return lt, gt


# applying randomized quicksort with optimization
def randomized_quicksort(arr, low, high):
    # continuing until partition is valid
    while low < high:
        # selecting random pivot index
        pivot_index = random.randint(low, high)
        # swapping pivot to end position
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

        # partitioning array into three parts
        lt, gt = partition_3way(arr, low, high)

        # choosing smaller side first to reduce recursion
        if lt - low < high - gt:
            randomized_quicksort(arr, low, lt - 1)
            low = gt + 1
        else:
            randomized_quicksort(arr, gt + 1, high)
            high = lt - 1


# applying deterministic quicksort with same idea
def deterministic_quicksort(arr, low, high):
    # continuing until partition is valid
    while low < high:
        # swapping first element to end as pivot
        arr[low], arr[high] = arr[high], arr[low]

        # partitioning array into three parts
        lt, gt = partition_3way(arr, low, high)

        # choosing smaller side first to reduce recursion
        if lt - low < high - gt:
            deterministic_quicksort(arr, low, lt - 1)
            low = gt + 1
        else:
            deterministic_quicksort(arr, gt + 1, high)
            high = lt - 1