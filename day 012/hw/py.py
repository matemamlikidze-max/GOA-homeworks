#1
#while ლოოპი არის რიცხვების ან სტიყვების გაციკვლა სანამ არ მივუთითებთ რომ გაჩერდეს
#2
my_age = 12
print(my_age)

#3
my_age = 12
number = 1

while number <= my_age:
    print(number)
    number += 1

#4
password = "MATE"
attempts = 0

while attempts < 3:
    guess = input("შეიყვანეთ პაროლი")

    if guess == password:
        print("პაროლი სწორია")
        
    else:
        print("პაროლი არასწორია!")
        attempts += 1

if attempts == 3:
    print("თქვენ ამოწურეთ მცდელობები")