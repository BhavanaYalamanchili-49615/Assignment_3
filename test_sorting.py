"""The program creates arrays of various varieties such as random, sorted, reverse-sorted and duplicates to test the performance of sorting. Each array is subjected to both randomized and deterministic quicksort algorithms and the execution times are taken to compare the efficiency of the method in relation to the type of input. Findings indicate the impact of pivot selection and array 
qualities on the speed of sorting."""
import numpy as np
import time
from Randomized_Quicksort import randomized_quicksort, deterministic_quicksort

# generating different types of test arrays
def test_sorting(n):
    # creating random array
    arr_random = np.random.randint(0, 1000, n).tolist()
    # creating sorted array
    arr_sorted = sorted(arr_random)
    # creating reverse sorted array
    arr_reverse = sorted(arr_random, reverse=True)
    # creating duplicate elements array
    arr_duplicates = [5] * n

    # storing all test cases
    cases = {
        "Random": arr_random,
        "Sorted": arr_sorted,
        "Reverse": arr_reverse,
        "Duplicates": arr_duplicates
    }

    # testing each case
    for name, arr in cases.items():
        # copying arrays for fair comparison
        arr1 = arr.copy()
        arr2 = arr.copy()

        # measuring randomized quicksort time
        start = time.time()
        randomized_quicksort(arr1, 0, len(arr1) - 1)
        rq_time = time.time() - start

        # measuring deterministic quicksort time
        start = time.time()
        deterministic_quicksort(arr2, 0, len(arr2) - 1)
        dq_time = time.time() - start

        # printing results
        print(f"{name} Input:")
        print(f"Randomized QS: {rq_time:.6f} sec")
        print(f"Deterministic QS: {dq_time:.6f} sec\n")


# running test function
test_sorting(1000)