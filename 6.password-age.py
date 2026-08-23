import random
age=int(input("Cколько вам лет?"))
passport=input("Есть ли у вас паспорт?(да/нет)").lower().strip()=="да"
if 18<=age:
    if passport:
        print("Доступ разрешен.")
    else:
        print("Необходимо предъявить паспорт.")
