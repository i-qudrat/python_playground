def is_valid_email(email):
    if " " in email:
        return False
    
    if '@' not in email and email.count('@') > 1:
        return False

    splitted_mail = email.split("@")

    name = splitted_mail[0]
    mail_com = splitted_mail[1]

    if name not in email or (name >= 'a' and name <= 'z'):
        return False

    if "." not in mail_com:
        return False

    if mail_com.startswith(".") or mail_com.endswith("."):
        return False

    else:
        return True
print(is_valid_email("@gmail.com"))
