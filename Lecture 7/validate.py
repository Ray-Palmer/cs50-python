email = input("What's your email? ").strip()

# ------ Version 1 ------
# if '@' in email and '.' in email:
#     print('Valid')
# else:
#     print('Invalid')


# ------ Version 2 ------
username, domain = email.split('@')

if username and domain.endswith('.edu'):
    print('Valid')
else:
    print('Invalid')
