
for x in range(0, 101):
    if x % 4 == 0 and x % 7 == 0:
        print("A szám osztható 4 el és 7 el")
    elif x % 4 == 0:
        print("A szam csak 4 el oszthato")
    elif x % 7 == 0:
        print("A szam csak 7 el oszthato")
    elif x % 3 == 0:
        print("test")