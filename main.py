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
        if role == "Администратор":
            print("делается")
        if role == "Гость":
            print("делается")

    print(f"Добро пожаловать, {role}!")
    Role()
    choice(role)