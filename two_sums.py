def two_sum(nums, target) -> list[int]:
    lesser_than_the_target = []
    
    for i, num in enumerate(nums):
        if num < target:
            lesser_than_the_target.append(num)
    return lesser_than_the_target
print(two_sum([2, 7, 11, 15], 9))

#     l = 0
#     r = len(lesser_than_the_target)-1
#     less = lesser_than_the_target.split(', ')
#     for i, numb in enumerate(less):
#         if (numb[l] + numb[r]) == target:
#             return i
#     return i
# print(two_sum([2, 7, 11, 15], 9))
