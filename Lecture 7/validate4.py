import re

email = input("What's your email? ").strip()


# --- [] только определенный символ
# --- [^] любой символ кроме ...
# if re.search(r"^[^@]+@[^@]+\.edu$", email):
#     print('Valid')
# else:
#     print('Invalid')

if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$", email):
    print('Valid')
else:
    print('Invalid')
