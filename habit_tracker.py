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
            if user_enters == 0:
                print('Скасовано')
                return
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
        print(f'{number}. {name} (серія {get_streak(habits[name])})')

def add_habit(habits):
    name = input('0.Скасувати\nНазва звички: ').strip()
    if name == '0':
        print('Скасовано')
        return
    if not name:
        print('Ти, бро, ще нічогісінько не написав ану давай но нормально напиши свою звичку!')
    elif name in habits:
        print('Така звичка вже є')
    else:
        habits[name] = []
        print(f'Звичка {name} додана успішно!')


def delete_habit(habits):
    name = choose_habit(habits, '0.Скасувати\nВиберіть нумерацію звички:')
    if name is None:
        return
    habits.pop(name)
    print(f'Звичка {name} успішно видалена')


def mark_done(habits):
    name = choose_habit(habits, '0.Скасувати\nЩо ж ти виконав сьогодні?\n')
    if name is None:
        return
    data_habit = str(date.today())
    if data_habit in habits[name]:
        print('Сьогодні вже відмічено бро!')
    else:
        habits[name].append(data_habit)
        print(f'Звичку {name} відмічено на {data_habit} ')

def get_streak(dates):
    series = 0
    data_habit = date.today()
    if str(data_habit) not in dates:
        data_habit -= timedelta(days=1)
    while True:
        if str(data_habit) in dates:
            series += 1
            data_habit -= timedelta(days=1)
        else:
            break
    return series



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






