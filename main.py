while True:
    def Error():
        print("Ошибка! Команда не прочитана!")

    def Role():
        role = input("Выберите пользователя: Администратор или Гость ")
        if role == "Администратор":
            password = input("Введите пароль ")
            if password == "1234":
                return role
            else:
                print("Неверный пароль!")
        if role == "Гость":
            return role
        else:
            Error()
    role = Role()
    def choice(role):import json

while True:
    def Error():
        print("Ошибка! Команда не прочитана!")

    def Role():
        role = input("Выберите пользователя: Администратор или Гость ")
        if role == "Администратор":
            password = input("Введите пароль ")
            if password == "1234":
                return role
            else:
                print("Неверный пароль!")
        if role == "Гость":
            return role
        else:
            Error()
    role = Role()
    def choice(role):
        print(f"Добро пожаловать, {role}!")
        if role == "Администратор":
            print("делается")
        if role == "Гость":
            print("Ознакомьтесь с нашим меню:")
            with open("menu.json", "r", encoding="utf-8") as f:
                menu = json.load(f)
            for name, price in menu.items():
                print(f"{name}: {price}")
            select = input("Что вы хотите заказать: ")
            if select in menu:
                print("Делается")

    Role()
    choice(role)
        if role == "Администратор":
            print("делается")
        if role == "Гость":
            print("делается")

    print(f"Добро пожаловать, {role}!")
    Role()
    choice(role)
