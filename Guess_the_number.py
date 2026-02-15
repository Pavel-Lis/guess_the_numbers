from random import randint
from time import sleep
print('Добро пожаловать в игру Guess_the_numbers!\n\nПри вводе чисел диапозона учтите что разница №1 и №2 должна быть равной или большей 50!\n\nЧисло №2 должно быть больше №1, иначе программа даст сбой!\n\nВ игре нету досрочного выхода!\n\nПриятной игры!')
while True:
    try:
        number_1 = int(input('\nВведите число №1:\n'))
        number_2 = int(input('\nВведите число №2:\n'))
        if number_1 == number_2:
            print('\nЧисло №1 не может быть равен числу №2! (№2 - №1 >= 50)')
            raise ValueError
        if number_2 - number_1 < 50:
            print('\nНеверно введен диапозон! (№2 - №1 >= 50)')
            raise ValueError
    except:
        print('\nПовторите попытку!')
    else:
        break
print(f'\nДиапозон принят!\n\nВаш диапозон {number_1} - {number_2}\n\nКомпьютер загадывает число!\n')
sleep(10)
accident = randint(number_1, number_2)
print('Компьютер уже загадал число!\n\nВаша задача угадать число компьютера за наименьшее количество ходов.\n\nУдачи!\n')
wrong_numbers = []
attempts = 0
while True:
    try:
        player = int(input(f'Введите число из диапозона {number_1} - {number_2}\n'))
        if player in wrong_numbers:
            print(f'\nЧисло {player} уже было!')
            raise ValueError
        elif number_1 <= player and number_2 >= player:
            print(f'\nЧисло {player} подходит!\n')
        else:
            print(f'\nЧисло {player} не из диапозона {number_1} - {number_2}')
            raise ValueError
        
    except:
        print('\nПопробуйте снова!\n')
        continue
    if player == accident:
        print('Число угадано!\n')
        break
    else:
        wrong_numbers.append(player)
        if player > accident:
            print('Число компьютера меньше!\n')
        else:
            print('Число компьютера больше!\n')