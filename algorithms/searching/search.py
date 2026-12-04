
def linear_search(data, target):
    """Search sequentially through a dataset."""
    for index, value in enumerate(data):
        if value == target:
            return index

    return -1


def binary_search(data, target):
    """Search a sorted dataset using binary search."""
    left = 0
    right = len(data) - 1

    while left <= right:
        mid = (left + right) // 2

        if data[mid] == target:
            return mid

        if data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
