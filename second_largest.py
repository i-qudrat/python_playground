def second_largest(nums) -> int:
    largest = nums[0]
    second_largest = 0
    for num in nums:
        if num > largest:
            largest = num

        if num != largest and num > second_largest:
            second_largest = num
    return second_largest

print(second_largest([4, 9, 2, 9, 7, 10]))