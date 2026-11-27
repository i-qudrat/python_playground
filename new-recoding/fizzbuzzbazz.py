def fizzbuzzbazz(ch):
    res = range(1, ch+1)
    print(res)

    num_list = []

    for num in res:
        num_list.append(num)
    print(num_list)

    checker = {3: "Fizz", 5: "Buzz", 7: "Bazz" }

    for index, num in enumerate(num_list):
        string = ""
        for key in checker:
            if num % key == 0:
                string += checker[key]
        if string:
            num_list[index] = string
        else:
            num_list[index] = str(num)

    return num_list
print(fizzbuzzbazz(25))











#     res = []
#     for i in range(1, ch+1):
#         if i % 3 == 0 and i % 5 == 0 and i % 7 == 0:
#             res.append("FizzBuzzBazz")
#         elif i % 3 == 0 and i % 5 == 0:
#             res.append("FizzBuzz")
#         elif i % 3 == 0 and i % 7 == 0:
#             res.append("FizzBazz")
#         elif i % 3 == 0:
#             res.append("Fizz")
#         elif i % 5 == 0:
#             res.append("Buzz")
#         elif i % 7 == 0:
#             res.append("Bazz")
#         else:
#             res.append(str(i))
#     return res


