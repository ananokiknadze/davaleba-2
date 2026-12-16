a = int(input("შეიყვანეთ პირველი კათეტი: "))
b = int(input("შეიყვანეთ მეორე კათეტი: "))

if a > 0 and b > 0:
    c = (a**2 + b**2) ** 0.5
    s = a * b / 2
    print("ჰიპოთენუზა:", round(c, 2))
    print("ფართობი:", s)
else:
    print("კათეტები უნდა იყოს დადებითი რიცხვები")



total = int(input("შეიყვანეთ წამების რაოდენობა: "))

hours = total // 3600
minutes = total % 3600 // 60
seconds = total % 60

print(total, "წამი არის", hours, "საათი,", minutes, "წუთი,", seconds, "წამი")
