import random 
print("Я загадал число от 1 до 100. Угадай!")
secret = random.randint(1, 100)
popytki = 0
while True:
    user_input = int(input('Введите число: '))
    popytki += 1

    if user_input < secret:
        print("БОЛЬШЕ")
    elif user_input > secret:
        print("МЕНЬШЕ")
    else:
        print(f"Вы угадали число! это было число: {secret}.")
        print(f"Количество попыток: {popytki}")
        break
