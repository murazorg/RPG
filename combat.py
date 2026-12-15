from random import randint
from time import sleep


def skill_id(skill_id):
    name = 'YOU ARE ABOBA'
    match skill_id:
        case 0 | 1 | 2:
            name = 'Каменная кожа'
        case 3 | 4 | 5:
            name = 'Земляные шипы'
        case 9:
            name = 'Гипоцентр'
        case 10 | 11 | 12:
            name = 'Водный щит'
        case 20 | 21 | 22:
            name = 'Поджиг'
        case 23:
            name = 'Огненный Аркан'
    return name


def check(timer, enemy, game):
    for i in timer:
        if i:
            i[0] -= 1
            i[1] -= 1
            if i[0] > 0:
                print('Оставшаяся длительность {0}: {1}'.format(skill_id(timer.index(i)), i[0]))
            elif i[0] == 0:
                print('Умение {0} перестало действовать'.format(skill_id(timer.index(i))))
                game.skills.disspell(game.player, enemy, timer.index(i))
            elif i[1] <= 0:
                print('Умение {0} снова доступно'.format(skill_id(timer.index(i))))
                index = timer.index(i)
                timer[index] = False
        continue


def skill_number(game):
    print('Выберите аспект:')
    if game.player.name_list[0:10].count(False) < len(game.player.name_list[0:10]):
        print('                              1  Аспект Земли')
    if game.player.name_list[10:13].count(False) < len(game.player.name_list[10:13]):
        print('                              2  Аспект Воды')
    if game.player.name_list[20:24].count(False) < len(game.player.name_list[20:24]):
        print('                              3  Аспект Огня')
    print('                              0  Назад')
    choice = input()
    match choice:
        case '1':
            for item in reversed(game.player.name_list[0:3]):
                if item:  # Скилл изучен
                    if game.player.duration[game.player.name_list.index(item)] is False:  # Его метод не применялся
                        if game.skills.mana_check(game.player.name_list.index(item)):
                            print('                              1    {0}'.format(item))
                        else:
                            print('Недостаточно маны!            1    {0}'.format(item))
                        break
            for item in reversed(game.player.name_list[3:6]):
                if item:
                    if game.player.duration[game.player.name_list.index(item)] is False:
                        if game.skills.mana_check(game.player.name_list.index(item)):
                            print('                              2    {0}'.format(item))
                        else:
                            print('Недостаточно маны!            2    {0}'.format(item))
                        break
            for item in reversed(game.player.name_list[9:10]):
                if item:
                    if game.player.duration[game.player.name_list.index(item)] is False:
                        if game.skills.mana_check(game.player.name_list.index(item)):
                            print('                              4    {0}'.format(item))
                        else:
                            print('Недостаточно маны!            4    {0}'.format(item))
                        break
            print('                              0    Назад')
            return 'earth'
        case '2':
            for item in reversed(game.player.name_list[10:13]):
                if item:
                    if game.player.duration[game.player.name_list.index(item)] is False:
                        if game.skills.mana_check(game.player.name_list.index(item)):
                            print('                              1    {0}'.format(item))
                        else:
                            print('Недостаточно маны!            1    {0}'.format(item))
                        break
            print('                              0    Назад')
            return 'water'
        case '3':
            for item in reversed(game.player.name_list[20:23]):
                if item:
                    if game.player.duration[game.player.name_list.index(item)] is False:
                        if game.skills.mana_check(game.player.name_list.index(item)):
                            print('                              2    {0}'.format(item))
                        else:
                            print('Недостаточно маны!            2    {0}'.format(item))
                        break
            for item in reversed(game.player.name_list[23:24]):
                if item:
                    if game.player.duration[game.player.name_list.index(item)] is False:
                        if game.skills.mana_check(game.player.name_list.index(item)):
                            print('                              3    {0}'.format(item))
                        else:
                            print('Недостаточно маны!            3    {0}'.format(item))
                        break
            print('                              0    Назад')
            return 'fire'
        case '0':
            return 'pass'


def select_skill(enemy, game):
    aspect = skill_number(game)
    if aspect == 'pass':
        return False
    choose = input()
    match aspect:
        case 'earth':
            match choose:
                case '1':
                    person_move = game.skills.stone_skin()
                    for item in reversed(game.player.name_list[0:3]):
                        if item:
                            game.player.duration[game.player.name_list.index(item)] = person_move
                            break
                    return True
                case '2':
                    person_move = game.skills.earth_spike(enemy)
                    for item in reversed(game.player.name_list[3:6]):
                        if item:
                            game.player.duration[game.player.name_list.index(item)] = person_move
                            break
                    return True
                case '4':
                    person_move = game.skills.gipocent(enemy)
                    game.player.duration[9] = person_move
                    return True
                case '0':
                    select_skill(enemy, game)
                case _:
                    select_skill(enemy, game)
        case 'water':
            match choose:
                case '1':
                    person_move = game.skills.water_shield()
                    for item in reversed(game.player.name_list[10:13]):
                        if item:
                            game.player.duration[game.player.name_list.index(item)] = person_move
                            break
                    return True
                case '0':
                    select_skill(enemy, game)
                case _:
                    select_skill(enemy, game)
        case 'fire':
            match choose:
                case '2':
                    person_move = game.skills.burning(enemy)
                    for item in reversed(game.player.name_list[20:23]):
                        if item:
                            game.player.duration[game.player.name_list.index(item)] = person_move
                            break
                    return True
                case '3':
                    person_move = game.skills.fire_arcan(enemy)
                    game.player.duration[23] = person_move
                    return True
                case '0':
                    select_skill(enemy, game)
                case _:
                    select_skill(enemy, game)


def enemy_effects(enemy, game):
    if 'Регенерация' in enemy.effects:
        percent = enemy.hp / enemy.max_hp
        if 0.9 <= percent < 1:
            enemy.hp += enemy.max_hp * 0.02
        if 0.7 <= percent < 0.9:
            enemy.hp += enemy.max_hp * 0.04
        if 0.5 <= percent < 0.7:
            enemy.hp += enemy.max_hp * 0.06
        if 0.3 <= percent < 0.5:
            enemy.hp += enemy.max_hp * 0.08
        if percent < 0.3:
            enemy.hp += enemy.max_hp * 0.1
        enemy.hp = round(enemy.hp)
        print(enemy.name, 'восстановил часть здоровья')
    if 'Малое заживление' in enemy.effects:
        if enemy.hp < enemy.max_hp:
            enemy.hp += 5
            print(enemy.name, 'восстановил часть здоровья')
    if 'Большое заживление' in enemy.effects:
        if enemy.hp < enemy.max_hp:
            enemy.hp += 12
            print(enemy.name, 'восстановил часть здоровья')


def debuff(enemy, game):
    if 'Огненный Аркан' in enemy.effects:
        dmg = enemy.take_mag_attack(enemy.hp * 0.1)
        print('Огненный Дух нанес {0} урона'.format(dmg))
    if 'Гипоцентр' in enemy.effects:
        dmg = enemy.take_mag_attack(50)
        print('Гипоцентр нанёс {0} урона'.format(dmg))
    if 'Поджиг. 1ур' in enemy.effects:
        dmg = enemy.take_mag_attack(game.player.agility * 0.25)
        print('Поджиг нанёс {0} урона'.format(dmg))
    if 'Поджиг. 2ур' in enemy.effects:
        dmg = enemy.take_mag_attack(game.player.agility * 0.5)
        print('Поджиг нанёс {0} урона'.format(dmg))
    if 'Поджиг. 3ур' in enemy.effects:
        dmg = enemy.take_mag_attack(game.player.agility * 0.75)
        print('Поджиг нанёс {0} урона'.format(dmg))


def person_effects(enemy, game):
    if 'Кольцо жизненной силы' in game.player.effects:
        print('Кольцо жизненной силы восстановило', round(game.player.heal(5)), 'здоровья')
    game.skills.condensate()
    game.skills.sea_snakes(enemy)


def other_buff(already_used, game):
    if game.artifacts.artefacts['Папаха победителя'][2]:
        if 'Воодушевление' in game.player.effects:
            if game.player.effects['Воодушевление'] > 1:
                game.player.effects['Воодушевление'] -= 1
                print('Оставшаяся длительность Воодушевления:', game.player.effects['Воодушевление'])
            else:
                print('\nВоодушевление от Папахи победителя перестало действовать')
                del game.player.effects['Воодушевление']
        if ('Воодушевление' not in game.player.effects) and (already_used[1] is False):
            print('\nПапаха победителя воодушевила вас, теперь вы чувствуете себя непобедимым')
            game.player.effects['Воодушевление'] = 3
            already_used[1] = True
    if 'Трансформация' in game.player.effects:
        if game.player.effects['Трансформация'] > 1:
            game.player.effects['Трансформация'] -= 1
            print('Оставшаяся длительность Трансформации:', game.player.effects['Трансформация'])
        else:
            print('\nСила трансформации иссякла и вы приземлились на землю')
            del game.player.effects['Трансформация']
    return already_used


def battle(enemy, game, arena=False):
    already_used = ['Папаха победителя', False]
    count = 1
    game.player.duration = [False, False, False, False, False, False, False, False, False, False,
                       False, False, False, False, False, False, False,
                       False, False, False, False, False, False, False]
    while enemy.hp > 0 and game.player.hp > 0:
        already_used = other_buff(already_used, game)
        game.skills.time_list = \
            [
                [4, 6], [5, 6], [6, 6], [0, 1], [0, 1], [0, 1], [None], [None], [None], [3, 6],
                [7, 3], [7, 3], [7, 3], [None], [None], [None], [None],
                [None], [None], [None], [2, 5], [3, 5], [4, 5], [5, 5]
            ]
        check(game.player.duration, enemy, game)
        sleep(1)
        enemy.battle_info()
        game.player.battle_info()
        while True:
            print('\nХод {0} как вы поступите?'.format(count))
            print('                              1    Атаковать')
            if game.player.name_list.count(False) < len(game.player.name_list):
                print('                              2    Использовать способность')
            # print(game.artifacts.artefact_skill)  # Для лого предметов
            number_true = 0
            for v in game.artifacts.artefact_skill.values():
                if v[0]: number_true += 1
            if number_true > 0:
                print('                              3    Использовать предмет')
            choose = input()
            match choose:
                case '1':
                    person_move = enemy.take_attack(game.player.dmg)
                    if 'Мираж' in game.player.effects:
                        print('Двойник атаковал')
                        double_move = enemy.take_attack(game.player.agility / 2)
                        if double_move:
                            print('Двойник нанёс', double_move, 'урона')
                    if person_move:
                        print(enemy.name, 'получил', person_move, 'урона')
                    break
                case '2':
                    if select_skill(enemy, game):
                        break
                    else:
                        continue
                case '3':
                    if game.artifacts.enter_artefact_skill(game.artifacts.print_artefact_skill(), game.player):
                        break
                    else:
                        continue
                case _:
                    continue
        sleep(0.5)
        person_effects(enemy, game)
        sleep(0.5)
        debuff(enemy, game)
        if enemy.hp <= 0:
            game.player.give_exp(enemy.exp)
            if 'Каменная кожа. 1ур' in game.player.effects:
                del game.player.effects['Каменная кожа. 1ур']
                game.player.armor -= 4
            if 'Каменная кожа. 2ур' in game.player.effects:
                del game.player.effects['Каменная кожа. 2ур']
                game.player.armor -= 8
            if 'Каменная кожа. 3ур' in game.player.effects:
                del game.player.effects['Каменная кожа. 3ур']
                game.player.armor -= 12
            if 'Водный щит. 1ур' in game.player.effects:
                del game.player.effects['Водный щит. 1ур']
                game.player.shield = 0
            if 'Водный щит. 2ур' in game.player.effects:
                del game.player.effects['Водный щит. 2ур']
                game.player.shield = 0
            if 'Водный щит. 3ур' in game.player.effects:
                del game.player.effects['Водный щит. 3ур']
                game.player.shield = 0
            if 'Движение маны' in game.player.effects:
                del game.player.effects['Движение маны']
            if 'Ослепление' in game.player.effects:
                del game.player.effects['Ослепление']
            if 'Яд гигантского паука' in game.player.effects:
                del game.player.effects['Яд гигантского паука']
            if 'Глубокие раны' in game.player.effects:
                del game.player.effects['Глубокие раны']
            if 'Мираж' in game.player.effects:
                del game.player.effects['Мираж']
            if 'Воодушевление' in game.player.effects:
                del game.player.effects['Воодушевление']
            if 'Трансформация' in game.player.effects:
                del game.player.effects['Трансформация']
            print('\nВы победили!\n')
            continue
        sleep(0.5)
        enemy_effects(enemy, game)
        enemy.enemy_move()
        count += 1
        # if len(game.player.duration) > 0:  # Для откладки duration
        #     print(game.player.duration)
        #     print(game.skills.time_list)
    if game.player.hp <= 0:
        if arena:
            print('\nВас избили до полусмерти, но милостивый распорядитель велел спасти вас. '
                  'За такой позор вы потеряли часть опыта')
            if 'Каменная кожа. 1ур' in game.player.effects:
                del game.player.effects['Каменная кожа. 1ур']
                game.player.armor -= 4
            if 'Каменная кожа. 2ур' in game.player.effects:
                del game.player.effects['Каменная кожа. 2ур']
                game.player.armor -= 8
            if 'Каменная кожа. 3ур' in game.player.effects:
                del game.player.effects['Каменная кожа. 3ур']
                game.player.armor -= 12
            if 'Водный щит. 1ур' in game.player.effects:
                del game.player.effects['Водный щит. 1ур']
                game.player.shield = 0
            if 'Водный щит. 2ур' in game.player.effects:
                del game.player.effects['Водный щит. 2ур']
                game.player.shield = 0
            if 'Водный щит. 3ур' in game.player.effects:
                del game.player.effects['Водный щит. 3ур']
                game.player.shield = 0
            if 'Движение маны' in game.player.effects:
                del game.player.effects['Движение маны']
            if 'Ослепление' in game.player.effects:
                del game.player.effects['Ослепление']
            if 'Яд гигантского паука' in game.player.effects:
                del game.player.effects['Яд гигантского паука']
            if 'Глубокие раны' in game.player.effects:
                del game.player.effects['Глубокие раны']
            if 'Мираж' in game.player.effects:
                del game.player.effects['Мираж']
            if 'Воодушевление' in game.player.effects:
                del game.player.effects['Воодушевление']
            if 'Трансформация' in game.player.effects:
                del game.player.effects['Трансформация']
            game.player.exp = 0
            game.player.hp = 10
            return False
        else:
            print('\nВы проиграли, игра окончена...')
            sleep(5)
            exit()
    return True


class CombatService:
    def __init__(self, game):
        self.game = game

    def battle(self, enemy, arena=False):
        previous_context = self.game.ui_context
        self.game.ui_context = 'combat'
        try:
            return battle(enemy, self.game, arena)
        finally:
            self.game.ui_context = previous_context
