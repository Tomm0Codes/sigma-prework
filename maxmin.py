"""Defining a function to get the minimum and maximum from a list of nums"""


def min_max(nums: list[int]) -> list[int]:
    '''This returns the minimum and maximum of an array of numbers in an array
    '''
    smallest = nums[0]
    largest = smallest
    for num in nums:
        if num > largest:
            largest = num
        elif num < smallest:
            smallest = num

    return [smallest, largest]


if __name__ == '__main__':
    array = [2, 4, 1, 0, 2, -1]
    print(min_max(array))
