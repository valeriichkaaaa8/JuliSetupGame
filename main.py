#main.py
import random
import time 

name=""
profession=""
hp=100
ivintare=[]
damage=25
gold=0

print("Добро пожаловать в мою игру. Как Вы хотите назвать персонажа?")
name=input()
print(f"Привет, {name}. Какой класс Вы хотите выбрать? (маг/воин/вор)")
profession=input()
while True:

    print("Вы стоите на распутье. Куда Вы хотите пойти?\n 1.Слева Вы видите заперый сундук.\n 2.Прямо Вы видите железную запертую дверь\n 3.Справа от Вас магический символ. ")
    choice=input("Какую дорогу выберете?")

    if choice=="1" and profession=="вор":
        print("Вы открыли сундук, успешно используя свои воровские навыки.")
        gold=gold+50
    elif choice=="2" and profession=="воин":
        print("Вы взломали железную дверь.")
        gold=gold+50
    elif choice=="3" and profession=="маг":
        print("Вы разгадали магический символ, используя старое заклинание.")
        gold=gold+50
    elif choice=="1" and profession=="маг":
        print("Вы открыли сундук, успешно используя свои магические навыки.")
        gold=gold+50
    elif choice=="2" and profession=="маг":
        print("Вы взломали железную дверь.")
        gold=gold+50
    else:
        print("Вы ничего не смогли сделать.")

    print(f"Вы продолжаете свой путь. У Вас {gold}")
    print("")
    time.sleep(4)

    monstr_hp=40
    monstr_damage=10
    print("Вы встретили  монстра.")
    while monstr_hp>0 and hp>0:
        print("Бьет герой.")
        monstr_hp=monstr_hp-damage-random.randint(1,10)
    
        if monstr_hp<=0:
            break
        print(f"У монстра осталось {monstr_hp}")   
        print("Бьет монстр.")
        hp=hp-monstr_damage
        print(f"У Вас осталось {hp}")

    if hp>0:
        print("Вы победили монстра!")
    else: 
        print("Вы погибли...")
        break
    print("")
print("Конец игры!")

