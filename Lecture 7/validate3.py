import re

email = input("What's your email? ").strip()


# --- ^ означает начало строки
# --- $ означает конец строки
if re.search(r"^.+@.+\.edu$", email):
    print('Valid')
else:
    print('Invalid')
