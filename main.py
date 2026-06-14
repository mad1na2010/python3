#16-masala
n1 = input("1-so'zni kiriting: ")
n2 = input("2-so'zni kiriting: ")
n3 = input("3-so'zni kiriting: ")

if len(n1) >= len(n2) and len(n1) >= len(n3):
    print("Eng katta so'z:", n1)
elif len(n2) >= len(n1) and len(n2) >= len(n3):
    print("Eng katta so'z:", n2)
else:
    print("Eng katta so'z:", n3)

