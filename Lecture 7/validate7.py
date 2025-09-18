import re

email = input("What's your email? ").strip()


# --- (A|B) is A OR B
# --- (...) is a group
# --- ? is 0 or 1
if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print('Valid')
else:
    print('Invalid')
