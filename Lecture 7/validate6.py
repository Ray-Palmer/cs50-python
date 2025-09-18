import re

email = input("What's your email? ").strip()


# --- re.IGNORECASE параметр, который говорит игнорировать заглавные или маленькие буквы
if re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE):
    print('Valid')
else:
    print('Invalid')
