# Input = input("Python is fun, and Python is powerful!")

def count_words(words: list[str]) -> dict[str, int]:
    count = {}
    for word in words:
        word = word.lower()
        word = word.replace(",", "")
        word = word.replace(".", "")

        if word in count:
            count[word] += 1
        else:
            count[word] = 1

    # return count
   
    for key, value in count.items():
        frequent = 0
        if value[count] > frequent:
            value = frequent
    return frequent

print(count_words('kkjjkh'))