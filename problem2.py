# Project 4
# CPSC 335
# Dyllan Cummings
# 12/4/26
import heapq


def merge_sorted_arrays(all_lists):
    merged_list = []
    min_heap = []

    # Insert the first element of each array
    for i in range(len(all_lists)):
        if len(all_lists[i]) > 0:
            heapq.heappush(min_heap, (all_lists[i][0], i, 0))

    # Continue until the heap is empty
    while min_heap:

        # Remove the smallest element
        value, array_index, element_index = heapq.heappop(min_heap)

        # Append the smallest element to the merged list
        merged_list.append(value)

        # Find the next element in the original array
        next_index = element_index + 1

        # Check if the next element exists
        if next_index < len(all_lists[array_index]):
            next_value = all_lists[array_index][next_index]

            heapq.heappush(min_heap, (next_value, array_index, next_index))

    return merged_list


def main():

    # Test case 1
    array_1 = [
        [2, 5, 9, 21],
        [-1, 0, 2],
        [-10, 81, 121],
        [4, 6, 12, 20, 150]
    ]

    # Test case 2
    array_2 = [
        [10, 17, 18, 21, 29],
        [-3, 0, 3, 7, 8, 11],
        [81, 88, 121, 131],
        [9, 11, 12, 19, 29]
    ]

    # Test case 3
    array_3 = [
        [-4, -2, 0, 2, 7],
        [4, 6, 12, 14],
        [10, 15, 25],
        [5, 6, 10, 20, 24]
    ]

    # Execute test case 1
    print("Test Case 1:")
    print(merge_sorted_arrays(array_1))
    print()

    # Execute test case 2
    print("Test Case 2:")
    print(merge_sorted_arrays(array_2))
    print()

    # Execute test case 3
    print("Test Case 3:")
    print(merge_sorted_arrays(array_3))
    print()


if __name__ == "__main__":
    main()
