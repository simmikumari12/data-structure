"""
You are given an array that consists of n >= 0 pairs of integers, and one 
unique number (total of 2n + 1 numbers).
Find the unique number.

"""

def find_unique_brute_force(arr):
    for num in arr:
        if arr.count(num) == 1:
            return num


def find_unique_ON_ON(arr):
    count_dict = {}
    for num in arr:
        count_dict[num] = count_dict.get(num, 0) + 1    
    for num in arr:    
        if count_dict[num] == 1:
                return num

def find_unique_ON_O1(arr):
    result = 0
    for num in arr:
        result ^= num
    return result
    


arr1 = [0, 2, -4, 5, 2, 0, -4]
arr2 = [3, 3, 3, 3, 6, 6, 7]
arr3 = [1, 1, 1, 1, 1, 1, 1, 1, 2]
arr4 = [1, 0, 1, 2, 4, 2, 4]
arr5 = [3]


# print(find_unique_brute_force(arr1))
# print(find_unique_brute_force(arr2))
# print(find_unique_brute_force(arr3))
# print(find_unique_brute_force(arr4))
# print(find_unique_brute_force(arr5))

# print(find_unique_ON_O1(arr1))
# print(find_unique_ON_O1(arr2))
# print(find_unique_ON_O1(arr3))
# print(find_unique_ON_O1(arr4))
# print(find_unique_ON_O1(arr5))

# print(find_unique_ON_ON(arr1))
# print(find_unique_ON_ON(arr2))
# print(find_unique_ON_ON(arr3))
# print(find_unique_ON_ON(arr4))
# print(find_unique_ON_ON(arr5))


