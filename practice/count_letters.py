def count_letters(text):
    #text = text.lower()


    vowel = "aeiouAEIOU" 
    vowel_count = 0
    cons_count = 0

    for letter in text:
        if 'a' <= letter <= 'z' or 'A' <= letter <= 'Z':
            if letter in vowel:
                vowel_count += 1
            else:
                cons_count += 1
    return (vowel_count, cons_count)
print(count_letters("AEIOU")) 

