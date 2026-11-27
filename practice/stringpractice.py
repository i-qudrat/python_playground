raw_records = [
    "  adeBAYO OLAWALE , lagos ,  Ade.Olawale@Mail.COM  ",
    "CHINEDU okafor,abuja,chinedu@gmail.com",
    "  funke   adeyemi ,  ibadan , funke@yahoo.com ",
    "TUNDE bakare , lagos , tunde.bakare@gmail",
]
def parse_record(record):

    text = record
    text = text.split(',')
    name = text[0].strip()
    name = name.split()
    name = " ".join(name)
    city = text[1].strip()
    email= text[2].strip()

    name = name.title()
    city = city.capitalize()
    result = {'name': name, 'city': city, 'email': email}

    return result

print(parse_record(raw_records[2]))

def all_result(records):
    results = []
    for text in records:
        results.append(parse_record(text))
    return results
print(all_result(raw_records))


# name = "funke    akindele"
# name = name.split()
# print(" ".join(name))

# for word in text.split(','):
#     word = word.strip()
#     print(word)
    
