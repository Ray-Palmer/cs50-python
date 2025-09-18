months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    date = input("Date: ").strip()
    try:
        month, day, year = date.split('/')
        if 1 <= int(month) <= 12 and 1 <= int(day) <= 31:
            break
    except:
        try:
            if ',' in date:
                month, day, year = date.split(' ')
                day = day.replace(',', '')

                for i in range(12):
                    if month == months[i]:
                        month = i + 1

                if 1 <= int(month) <= 12 and 1 <= int(day) <= 31:
                    break
        except:
            print()

print(f"{year}-{int(month):02}-{int(day):02}")
