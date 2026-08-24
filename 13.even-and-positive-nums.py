count=0
for i in range(10):
    number=int(input("Введите номер человека:"))
    if number>0 and number%2==0: 
        count+=1
print("Количество корректных номеров (чётных и положительных):", count)
