import re

email = input("What's your email? ").strip()

# --- * значит 0 значений или больше
# if re.search('..*@..*', email):
#     print('Valid')
# else:
#     print('Invalid')


# --- + значит минимум 1 значение или больше
if re.search('.+@.+', email):
    print('Valid')
else:
    print('Invalid')
