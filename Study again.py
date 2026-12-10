import json

from datetime import date, timedelta


def save_habits(habits):

    with open('habits.json', 'w', encoding='utf-8') as f:
        json.dump(habits, f)

def load_habits():
    try:
        with open('habits.json', 'r', encoding='utf-8') as f:
            loaded = json.load(f)

    except FileNotFoundError:
        loaded = {}
    return loaded


def choose_habit(habits,question):
    if len(habits) == 0:
        print('А тут ще нема нічого')
        return
    else:
        show_habits(habits)

    while True:
        try:
            user_enters = int(input(question))
            if 1 <= user_enters <= len(habits):
                names = list(habits)
                name = names[user_enters - 1]
                return name
            else:
                print(f'Ти десь бачиш {user_enters}????\nВийди і зайди нормально')
        except ValueError:
            print('Це шось не то, спробуй знову')


def show_habits(habits):
    for number, name in enumerate(habits, 1):
        print(f'{number}. {name}')

def add_habit(habits):
    name = input('Назва звички: ').strip()
    if name in habits:
        print('Така звичка вже є')
    else:
        habits[name] = []
        print(f'Звичка {name} додана успішно!')

def delete_habit(habits):
    if len(habits) == 0:
        print('А тут ще нема нічого')
    else:
        show_habits(habits)
        try:
            select_delete = int(input(f'Виберіть нумерацію звички:'))

            if 1 <= select_delete <= len(habits):
                names = list(habits)
                name = names[select_delete - 1]
                habits.pop(name)
                print(f'Звичка {name} успішно видалена')
            else:
                print(f'Ти десь бачиш {select_delete}????\nВийди і зайди нормально')
        except ValueError:
            print('Це шось не то, спробуй знову')

def mark_done(habits):
    name = choose_habit(habits, 'Що ж ти виконав сьогодні?\n')
    if name is None:
        return
    data_habit = str(date.today())
    if data_habit in habits[name]:
        print('Сьогодні вже відмічено бро!')
    else:
        habits[name].append(data_habit)
        print(f'Звичку {name} відмічено на {data_habit} ')




habits = load_habits()

while True:

    print('1. Мої звички')
    print('2. Додати звичку')
    print('3. Видалити звичку')
    print('4. Відмітити звичку')
    print('0. Вихід')
    choices = input('Виберіть пункт: ').strip()

    if choices == '1':
        if len(habits) == 0:
            print('Тут ще нічого нема бро(\nГайда довавати!')
        else:
            show_habits(habits)


    elif choices == '2':
        add_habit(habits)
        save_habits(habits)

    elif choices == '3':
        delete_habit(habits)
        save_habits(habits)
    elif choices == '4':
        mark_done(habits)
        save_habits(habits)

    elif choices == '0':
        break
    else:
        print(f'І де ти тут бачиш {choices}?????????\nНормально вибери')






