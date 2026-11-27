def  is_letter(ch) -> bool:
    # if 'a' <= ch <= 'z' or 'A' <= ch <= 'Z':
    #     return True
    if ch.isalpha():
        return True

    return False

def is_palindrome(text) -> bool:
    text = text.lower() 
    l = 0
    r = len(text)-1           
    while l < r:
        if not is_letter(text[l]):
            l +=1
            continue
        if not is_letter(text[r]):
            r -=1
            continue

        if text[l] != text[r]:
             return False
        else:
             l+=1
             r-=1
    return True
    
print(is_palindrome('Was it a car or a cat I saw?'))
            
# issues i encountered
# 1. how to skip spaces and punctuation
# 2. where to correctly place the return statement 