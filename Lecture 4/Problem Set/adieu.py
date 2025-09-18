import inflect

p = inflect.engine()

names = []

while True:
    try:
        prompt = input("Name: ")
    except EOFError:
        break
    else:
        names.append(prompt)

output = p.join(names)
print("Adieu, adieu, to", output)
