question = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().strip().replace('-', ' ')

if question == '42':
    print('Yes')
elif question == 'forty two':
    print('Yes')
else:
    print('No')
