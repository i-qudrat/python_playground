stack = [1, 2, 3, 4, 5]


def reverse_stack(stack: list):

    # stack = [1, 2, 3, 4, 5]
    if len(stack) == 0:
        return stack
    
    return reverse_stack((stack[1:])) + [stack[0]]

    
print(reverse_stack([1, 2, 3, 4, 5]))


print(stack)
print(len(stack))
print(type(stack))