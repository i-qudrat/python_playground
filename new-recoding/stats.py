# numb = [4, 9, 2, 7]
def stats(nums):
    total = 0
    largest = 0
    smallest = nums[0]
    for num in nums:
        total += num
        
        if num > largest:
            largest = num
    # return largest
        if num < smallest:
            smallest = num

    average = total/ len(nums)
    # return smallest
    return smallest, largest, average
print(stats([4, 9, -2, 7]))