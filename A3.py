passwords = []
quantity = input()

for i in range(int(quantity)):
    passwords.append(input())

def x_contains_one_of_y(x: str, y: str):
    for syllable in y:
        if syllable in x:
            return True
    return False

for password in passwords:
    if not x_contains_one_of_y(password, "abcdefghijklmnopqrstuvwxyz"):
        print("voldoet niet 1")
    elif not x_contains_one_of_y(password, "ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        print("voldoet niet 2")
    elif not x_contains_one_of_y(password, "1234567890"):
        print("voldoet niet 3")
    elif not x_contains_one_of_y(password, "+_)(*&^%$#@!./,;{}"):
        print("voldoet niet 4")
    elif len(password) < 12:
        print("voldoet niet 5")
    elif len(password) > 30:
        print("voldoet niet 6")
    else:
        print("voldoet wel")