Randomized Quicksort and chaining analysis in Hashing

Overview

There are two algorithms that are compared in this project

1. Randomized Quicksort: This is a sorting algorithm that enhances the performance by picking a random pivot, to prevent worst-case sorting.
2. Hashing with Chaining: An option to deal with the collisions in hash tables, the linked lists are the way to store the key-value pairs.

The analysis is based on the performance of these algorithms in various conditions, such as random, sorted, reverse-sorted and duplicate data.

Requirements

- Python 3.x
- numpy library

Install the necessities with: pip install numpy

Running the Code

1. Clone the repository:
   git clone https://github.com/BhavanaYalamanchili-49615/Assignment3

2. In order to execute the Randomized Quicksort:
   python randomized_quicksort.py

3. In order to carry out the Hashing with Chaining:
   python hashing_with_chaining.py

4. test_sorting

Findings

- Randomized Quicksort: Is of average time complexity O(nlogn). It works well on random, sorted and reverse-sorted arrays.
- Hashing with Chaining: (Insert, search, delete) operations take O(1 + 1/load-factor) time. The load factor deteriorates performance whereas resizing and rehashing make it efficient.

Conclusion

Randomized Quicksort is more efficient and Hashing with Chaining is more efficient and resistant to worst-case scenarios and good load factor management respectively.