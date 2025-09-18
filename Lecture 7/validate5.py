import re

email = input("What's your email? ").strip()


# --- \w represents a "word character"(as well as numbers and the underscore)
if re.search(r"^\w+@\w+\.edu$", email):
    print('Valid')
else:
    print('Invalid')
