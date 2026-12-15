from random import randint
from time import sleep

from enemy_system import random_enemy
from table_format import simple_grid


class Character:
    def __init__(self, game):
        self.game = game
        print('Введите имя для своего персонажа')
        self.name = input()
        self.strength = 0
        self.agility = 0
        self.intellect = 0
        self.hp = 120
        self.max_hp = 120
        self.shield = 0
        self.dmg = 20
        self.mp = 50
        self.max_mp = 50
        self.amp_mag_dmg = 0
        self.armor = 2
        self.mag_resist = 0.1
        self.lvl = 1
        self.points = 0
        self.exp = 0
        self.name_list = [False, False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False]
        self.effects = {}
        self.duration = [False, False, False, False, False, False, False, False, False, False,
                         False, False, False, False, False, False, False,
                         False, False, False, False, False, False, False]
        self.advice = 1

    def menu(self):
        self.game.ui_context = 'menu'
        a = False
        print('')
        print('МЕНЮ')
        print('Информация о персонаже:       1')
        print('Отправиться в путь:           2')
        print('Пойти в колизей:              3')
        print('Отдохнуть:                    4')
        if self.points > 0:
            a = True
            print('Поднять уровень:              5')
        choose = input()
        match choose:
            case '1':
                self.info()
            case '2':
                print('Минимальный рекомендуемый уровень: {0}. Желаете отправиться в путь?'.format(self.advice))
                print('Да:                           1')
                print('Нет:                          0')
                if input() == '1':
                    return True
                else:
                    self.menu()
            case '3':
                self.arena()
                self.menu()
            case '4':
                self.chill()
            case '5':
                if a:
                    self.lvl_up()
                else:
                    self.menu()
            case _:
                print('Неопознанная команда, возвращение в меню...')
                sleep(1)
                self.menu()

    def print_skills(self):
        a = []
        for item in reversed(self.name_list[0:3]):
            if item:
                a.append(item)
                break
        for item in reversed(self.name_list[3:6]):
            if item:
                a.append(item)
                break
        for item in reversed(self.name_list[6:9]):
            if item:
                a.append(item)
                break
        if self.name_list[9]:
            a.append(self.name_list[9])
        for item in reversed(self.name_list[10:13]):
            if item:
                a.append(item)
                break
        for item in reversed(self.name_list[13:16]):
            if item:
                a.append(item)
                break
        if self.name_list[16]:
            a.append(self.name_list[16])
        for item in reversed(self.name_list[17:20]):
            if item:
                a.append(item)
                break
        for item in reversed(self.name_list[20:23]):
            if item:
                a.append(item)
                break
        if self.name_list[23]:
            a.append(self.name_list[23])
        return a

    def print_effects(self):
        a = []
        for keys in self.effects:
            if self.effects.get(keys):
                a.append(keys)
        return a

    def info(self):
        self.game.ui_context = 'character'
        print('')
        table_1 = ['Имя', self.name, 'Уровень', self.lvl, 'Очки', self.points]
        table_2 = ['Сила', self.strength, 'Здоровье', self.hp, 'Сопр.магии', '{0}%'.format(round((self.mag_resist * 100), 1)) ]
        table_3 = ['Ловкость', self.agility, 'Урон', self.dmg, 'Броня', round(self.armor, 1)]
        table_4 = ['Интеллект', self.intellect, 'Мана', self.mp, 'Колдовство', '{0}%'.format(self.amp_mag_dmg)]
        table_all = [table_1, table_2, table_3, table_4]
        print(simple_grid(table_all))
        print('Умения:           ', self.print_skills())
        print('Рюкзак:            [', *self.game.artifacts.not_equipment(), ']', sep='')
        print('Экипировано:')
        self.game.artifacts.equipment()
        print('Экипировать/снять: 1')
        # print('LOGO:              2')
        print('Назад:             0')
        choose = input()
        match choose:
            case '1':
                print('\nВведите номер предмета, который хотите экипировать...')
                id = input()
                self.game.artifacts.wear(int(id), self)
                self.info()
            # case '2':
            #     print(self.game.artifacts.artefacts)
            #     self.info()
            case '0':
                self.menu()
            case _:
                print('Неопознанная команда, возвращение в меню...')
                sleep(1)
                self.menu()

    def battle_info(self):
        print('')
        print(self.name)
        table_1 = ['Здоровье', self.hp, 'Сопр.магии', '{0}%'.format(round((self.mag_resist * 100), 1))]
        table_2 = ['Урон', self.dmg, 'Броня', '{0}({1}%)'.format(round(self.armor, 1), format(round(self.armor_impact() * 100)))]
        table_3 = ['Мана', self.mp, 'Щит', self.shield]
        table_all = [table_1, table_2, table_3]
        print(simple_grid(table_all))
        print('Активные эффекты:', self.print_effects(), '\n')

    def armor_impact(self):
        damage_reduction = ((0.05 * self.armor) / (1 + 0.05 * self.armor))
        # print('Physical damage reduction: ', damage_reduction, '%', sep='')  #- Для проверки формулы брони в бою
        return round(damage_reduction, 2)

    def change_attribute(self, attribute_name, value):
        match attribute_name:
            case 'strength':
                self.strength += value
                self.max_hp += 10 * value
                if self.hp > self.max_hp:
                    self.hp = self.max_hp
                self.mag_resist += round((0.001 * value), 3)
            case 'agility':
                self.agility += value
                self.dmg += 1 * value
                self.armor += 0.2 * value
            case 'intellect':
                self.intellect += value
                self.max_mp += 5 * value
                if self.mp > self.max_mp:
                    self.mp = self.max_mp
                self.amp_mag_dmg += 0.25 * value

    def restoration(self):
        self.game.artifacts.update()
        self.hp = self.max_hp
        self.mp = self.max_mp

    def heal(self, value):
        if self.hp < self.max_hp:
            heal = value * (1 + (self.amp_mag_dmg / 100))
            self.hp += round(heal)
            if self.hp > self.max_hp:
                self.hp = self.max_hp
            return heal
        return 0

    def chill(self):
        if self.hp == self.max_hp and self.mp == self.max_mp:
            print('\nВы чувствуете себя хорошо')
            self.menu()
        else:
            print('Вы решили немного покимарить', end='')
            for i in range(5):
                i += 1
                sleep(1)
                print('.', end='')
            self.restoration()
            print('\nВы проснулись и чувствуете что хорошо отдохнули')
            self.menu()

    def give_exp(self, value):
        self.exp += value
        exp_for_lvl = round(((self.lvl + 1) * 100) * (0.4 + (0.1 * self.lvl)))
        if self.exp >= exp_for_lvl:
            self.points += 1
            self.exp -= exp_for_lvl

    def arena(self):
        self.game.ui_context = 'story'
        print('Вы пошли в местный колизей')
        input()
        print('Здешний распорядитель предложил вам два варианта:\n'
              '1. Выйти первым номером и развеселить публику, став звездой этого дня\n'
              '2. Выйти вторым номером и заполнить пустое время\n'
              'Что выберете вы?')
        choice = input()
        match choice:
            case '1':
                print('Дождавшись своего часа, вы вышли на арену. На противоположной стороне вас поджидал')
                x = random_enemy(self, 'normal')
                enemy = self.game.create_enemy(x)
                if self.game.combat.battle(enemy, True) is False: return False
                print('Прикончив первого соперника, под возгласы публики, на арену вышел второй')
                x = random_enemy(self, 'normal')
                enemy = self.game.create_enemy(x)
                if self.game.combat.battle(enemy, True) is False: return False
                print('Когда вы расправились со вторым, арена задрожала от множества криков. \n'
                      'Но было рано придаваться славе, перед вами был выпущен последний соперник')
                x = random_enemy(self, 'hard')
                enemy = self.game.create_enemy(x)
                if self.game.combat.battle(enemy, True) is False: return False
                print('Все зрители были в восторге, а вы, окончив грандиозное представление и взяв награду, ушли домой...')
                if self.game.artifacts.artefacts['Папаха победителя'][1] is False:
                    self.game.artifacts.get_artefact('Папаха победителя')
                return True
            case '2':
                print('Дождавшись своего часа, вы вышли на арену. На противоположной стороне вас поджидал')
                x = random_enemy(self, 'easy')
                enemy = self.game.create_enemy(x)
                if self.game.combat.battle(enemy, True) is False: return False
                print('Прикончив первого соперника, на арену вышел второй')
                x = random_enemy(self, 'easy')
                enemy = self.game.create_enemy(x)
                if self.game.combat.battle(enemy, True) is False: return False
                print('Когда вы расправились со вторым, перед вами был выпущен последний соперник')
                x = random_enemy(self, 'normal')
                enemy = self.game.create_enemy(x)
                if self.game.combat.battle(enemy, True) is False: return False
                print('Под аплодисменты зрителей вы, окончив эту схватку победой, ушли домой...')
                return True
            case _:
                print('Неопознанная команда, возвращение в колизей...')
                self.arena()



    def lvl_up(self):
        increase = 5
        print('Какой атрибут вы желаете увеличить на {0} единиц?'.format(increase))
        print('                              1    Силу')
        print('                              2    Ловкость')
        print('                              3    Интеллект')
        print('                              4    ИНФО')
        choose = input()
        match choose:
            case '1':
                self.change_attribute('strength', increase)
                print('Сила увеличена на {0}!'.format(increase))
                self.points -= 1
                self.lvl += 1
                self.restoration()
            case '2':
                self.change_attribute('agility', increase)
                print('Ловкость увеличена на {0}!'.format(increase))
                self.points -= 1
                self.lvl += 1
                self.restoration()
            case '3':
                self.change_attribute('intellect', increase)
                print('Интеллект увеличен на {0}!'.format(increase))
                self.points -= 1
                self.lvl += 1
                self.restoration()
            case '4':
                print('Cила увеличивает живучесть и устойчивость к магии')
                print('Ловкость оттачивает ваши атаки и смягчает получаемые удары')
                print('Интеллект увеличивает запас маны и силу заклинаний')
                print('\nВведите что-нибудь для продолжения...')
                input()
                self.lvl_up()
            case _:
                print('Неопознанная команда, возвращение в меню...')
                sleep(1)
                self.menu()
        self.change_attribute('strength', 1)
        self.change_attribute('agility', 1)
        self.change_attribute('intellect', 1)
        self.restoration()
        self.game.skills.new()
        self.menu()

    def take_attack(self, enemy, attack):
        if 'Гипоцентр' in enemy.effects:
            if randint(0, 100) <= 25:
                print('Противник промахнулся')
                return False
        if 'Мираж' in self.effects:
            if randint(0, 100) <= 30:
                print('Противник попал по иллюзии и та растворилась')
                del self.effects['Мираж']
                return False
        if 'Гнев орка' in enemy.effects:
            if randint(0, 100) <= 20:
                attack = attack * 1.5
                print(enemy.name, 'совершил критическую атаку!')
        if 'Ядовитые жвалы' in enemy.effects:
            if 'Яд гигантского паука' not in self.effects:
                self.effects['Яд гигантского паука'] = True
            else:
                print('Яд нанёс', self.take_mag_attack(10), 'урона')
        if 'Глубокие раны' in enemy.effects:
            if 'Глубокие раны' in self.effects:
                self.effects['Глубокие раны'] += 6
            else:
                self.effects['Глубокие раны'] = 6
            attack += self.effects['Глубокие раны']
        attack -= self.game.skills.inertial_damping(attack)  # Attack reduced block
        impact = attack - (attack * self.armor_impact())
        if 'Трансформация' in self.effects:
            impact *= 0.1
        if 'Демоническая кровь' in enemy.effects:
            if randint(0, 100) <= 20:
                enemy.hp += round(impact * 0.33)
                print(enemy.name, 'в ярости наполнил оружие демонической энергией и восстановил {0} здоровья!'.format(round(impact * 0.2)))
        self.hp -= round(impact)
        return round(impact)

    def take_mag_attack(self, mag_attack):
        if 'Мираж' in self.effects:
            if randint(0, 100) <= 30:
                print('Противник попал по иллюзии и та растворилась')
                del self.effects['Мираж']
                return False
        if self.shield > 0:
            dmg_on_shield = self.shield - mag_attack
            if dmg_on_shield <= 0:
                dmg_on_shield = self.shield
            mag_attack -= self.shield
            if mag_attack > 0:
                print('Магический щит поглотил {0} магического урона и разрушился'.format(dmg_on_shield))
            elif mag_attack <= 0:
                print('Магический щит поглотил {0} магического урона'.format(dmg_on_shield))
                mag_attack = 0
        impact = mag_attack - (mag_attack * self.mag_resist)
        if 'Трансформация' in self.effects:
            impact *= 0.1
        self.hp -= round(impact)
        return round(impact)

    def dispelling(self):
        if 'Мираж' in self.effects:
            if randint(0, 100) <= 30:
                print('Противник попал по иллюзии и та растворилась')
                del self.effects['Мираж']
                return False
        if 'Каменная кожа. 1ур' in self.effects:
            del self.effects['Каменная кожа. 1ур']
            self.armor -= 4
            self.duration[0][0] = 0
        if 'Каменная кожа. 2ур' in self.effects:
            del self.effects['Каменная кожа. 2ур']
            self.armor -= 8
            self.duration[1][0] = 0
        if 'Каменная кожа. 3ур' in self.effects:
            del self.effects['Каменная кожа. 3ур']
            self.armor -= 12
            self.duration[2][0] = 0
        if 'Водный щит. 1ур' in self.effects:
            del self.effects['Водный щит. 1ур']
            self.shield = 0
            self.duration[10][0] = 0
        if 'Водный щит. 2ур' in self.effects:
            del self.effects['Водный щит. 2ур']
            self.shield = 0
            self.duration[11][0] = 0
        if 'Водный щит. 3ур' in self.effects:
            del self.effects['Водный щит. 3ур']
            self.shield = 0
            self.duration[12][0] = 0
        if 'Трансформация' in self.effects:
            del self.effects['Трансформация']
        print('Вам развеяли положительные эффекты')
