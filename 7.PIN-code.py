card=random.randint(0,1)==1
if card:
    code=int(input("Введите Pin-код:"))==1111
    if code:
        print("Операция разрешена.")
    else:
        print("Неверный PIN-код.")
else:
      print("Вставьте карту.") 
