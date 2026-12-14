from random import randint

from table_format import simple_grid


class Enemy:
    hp = 0
    dmg = 0
    mp = 0
    armor = 0
    mag_resist = 0
    effects = {}

    def __init__(self, name, game):
        self.game = game
        self.name = name
        match self.name:
            case 'Гоблин':
                self.hp = 70
                self.dmg = 8
                self.mp = 0
                self.armor = 2
                self.mag_resist = 0.1
                self.effects = {}
                self.exp = 50
            case 'Орк':
                self.hp = 150
                self.dmg = 14
                self.mp = 0
                self.armor = 8
                self.mag_resist = 0.15
                self.effects = {'Гнев орка': True}
                self.exp = 120
            case 'Огр':
                self.hp = 200
                self.max_hp = 200
                self.dmg = 24
                self.mp = 80
                self.armor = 7
                self.mag_resist = 0.05
                self.effects = {'Регенерация': True}
                self.exp = 350
            case 'Циклоп':
                self.hp = 400
                self.dmg = 56
                self.mp = 0
                self.armor = 15
                self.mag_resist = 0.15
                self.effects = {'Ярость': False, 'Крепкая кожа': True}
                self.exp = 720
            case 'Урук-хай':
                self.hp = 500
                self.dmg = 65
                self.mp = 0
                self.armor = 16
                self.mag_resist = 0.15
                self.effects = {'Гнев орка': True, 'Демоническая кровь': True, 'Мираж': True}
                self.exp = 1000
            case 'Малый энт':
                self.hp = 90
                self.max_hp = 90
                self.dmg = 7
                self.mp = 0
                self.armor = 4
                self.mag_resist = 0.1
                self.effects = {'Малое заживление': True}
                self.exp = 60
            case 'Гигантский паук':
                self.hp = 110
                self.dmg = 8
                self.mp = 0
                self.armor = 4
                self.mag_resist = 0.1
                self.effects = {'Ядовитые жвалы': True}
                self.exp = 100
            case 'Сатир':
                self.hp = 190
                self.dmg = 12
                self.mp = 200
                self.armor = 6
                self.mag_resist = 0.25
                self.effects = {'Порождение магии': True, 'Ослепление': True,
                                'Восстановление': True, 'Движение маны': True}
                self.exp = 220
            case 'Беорн':
                self.hp = 330
                self.dmg = 20
                self.mp = 0
                self.armor = 12
                self.mag_resist = 0.1
                self.effects = {'Глубокие раны': True, 'Обновление': 3}
                self.exp = 500
            case 'Большой энт':
                self.hp = 500
                self.max_hp = 500
                self.dmg = 70
                self.mp = 120
                self.armor = 16
                self.mag_resist = 0.1
                self.effects = {'Большое заживление': True, 'Шипы': True, 'Цветение': True, 'Развеивание': True}
                self.exp = 800

    def enemy_move(self):
        match self.name:
            case 'Гоблин' | 'Орк' | 'Огр' | 'Циклоп' | 'Малый энт' | 'Гигантский паук' | 'Урук-хай':
                dmg = self.game.player.take_attack(self, self.dmg)
                if dmg: print('Вы получили {0} урона'.format(dmg))
                if 'Мираж' in self.effects:
                    dmg = self.game.player.take_attack(self, self.dmg)
                    if dmg: print('Второй Вожак атаковал и вы получили {0} урона'.format(dmg))
                return True
            case 'Сатир':
                if self.effects['Ослепление']:
                    self.game.player.effects['Ослепление'] = True
                    print('Вы ослеплены!')
                    self.effects['Ослепление'] = False
                    self.mp -= 30
                    return True
                if self.hp <= 80 and self.effects['Восстановление'] and self.mp >= 50:
                    self.hp += 100
                    self.mp -= 50
                    print('Сатир применил шаманскую магию и исцелил себя')
                    self.effects['Восстановление'] = False
                    return True
                if self.mp >= 20:
                    self.mp -= 20
                    if 'Воодушевление' not in self.game.player.effects:
                        if 'Движение маны' in self.game.player.effects:
                            self.game.player.effects['Движение маны'] += 2
                        else:
                            self.game.player.effects['Движение маны'] = 2
                        self.hp += self.game.player.take_mag_attack(self.game.player.effects['Движение маны'])
                        if self.game.player.mp > 0:
                            self.mp += self.game.player.effects['Движение маны']
                            self.game.player.mp -= self.game.player.effects['Движение маны']
                            if self.game.player.mp < 0:
                                self.game.player.mp = 0
                        print('Сатир расшатал внутренние потоки и выжег', self.game.player.effects['Движение маны'], 'здоровья и маны')
                        return True
                    else:
                        print('Папаха победителя защитила вас от колдунства')
                        return True
                dmg = self.game.player.take_attack(self, self.dmg)
                if dmg: print('Вы получили {0} урона'.format(dmg))
                return True
            case 'Беорн':
                if self.hp <= 300 and self.effects['Обновление'] == 3:
                    self.dispelling()
                    self.effects['Обновление'] -= 1
                if self.hp <= 200 and self.effects['Обновление'] == 2:
                    self.dispelling()
                    self.effects['Обновление'] -= 1
                if self.hp <= 100 and self.effects['Обновление'] == 1:
                    self.dispelling()
                    self.effects['Обновление'] -= 1
                dmg = self.game.player.take_attack(self, self.dmg)
                if dmg: print('Вы получили {0} урона'.format(dmg))
                return True
            case 'Большой энт':
                if ('Каменная кожа. 1ур' or 'Каменная кожа. 2ур' or 'Каменная кожа. 3ур' or 'Водный щит. 1ур' or
                        'Водный щит. 2ур' or 'Водный щит. 3ур' or 'Трансформация') in self.game.player.effects and self.mp >= 30:
                    self.mp -= 30
                    self.game.player.dispelling()
                    return True
                if self.mp >= 30 and randint(0, 100) <= 33:
                    self.mp -= 30
                    if 'Воодушевление' not in self.game.player.effects:
                        print(self.name, 'попытался внедрить в вас побег и нанёс {0} урона'.format(self.game.player.take_mag_attack(50)))
                        return True
                    else:
                        print('Папаха победителя защитила вас от колдунства')
                        return True
                else:
                    dmg = self.game.player.take_attack(self, self.dmg)
                    if dmg: print('Вы получили {0} урона'.format(dmg))
                    return True

    def dispelling(self):
        if 'Поджиг. 1ур' in self.effects:
            del self.effects['Поджиг. 1ур']
            self.game.player.duration[20][0] = 0
        if 'Поджиг. 2ур' in self.effects:
            del self.effects['Поджиг. 2ур']
            self.game.player.duration[21][0] = 0
        if 'Поджиг. 3ур' in self.effects:
            del self.effects['Поджиг. 3ур']
            self.game.player.duration[22][0] = 0
        print(self.name, 'развеял отрицательные эффекты')

    def print_effects(self):
        a = []
        for keys in self.effects:
            if self.effects.get(keys):
                a.append(keys)
        return a

    def battle_info(self):
        print(self.name)
        table_1 = ['Здоровье', self.hp, 'Сопр.магии', '{0}%'.format(round((self.mag_resist * 100), 1))]
        table_2 = ['Урон', self.dmg, 'Броня',
                   '{0}({1}%)'.format(round(self.armor, 1), format(round(self.armor_impact() * 100)))]
        table_3 = ['Мана', self.mp]
        table_all = [table_1, table_2, table_3]
        print(simple_grid(table_all))
        print('Активные эффекты:            ', self.print_effects())

    def armor_impact(self):
        damage_reduction = ((0.05 * self.armor) / (1 + 0.05 * self.armor))
        return round(damage_reduction, 2)

    def take_attack(self, attack):
        if 'Ослепление' in self.game.player.effects:
            if randint(0, 100) <= 25:
                print('Критический промах!')
                return False
        if 'Мираж' in self.effects:
            if randint(0, 100) <= 30:
                print('Ваша атака попала по иллюзии и развеяла её')
                del self.effects['Мираж']
                return False
        if 'Крепкая кожа' in self.effects:
            attack - 10
            print('Крепкая кожа выдержала часть урона')
        if 'Кулон смерти' in self.game.player.effects:
            if 'Кулон смерти' not in self.effects:
                self.effects['Кулон смерти'] = True
                self.armor -= 2
        if 'Шипы' in self.effects:
            dmg = self.game.player.take_attack(self, 10)
            if dmg:
                print('Шипы нанесли {0} урона'.format(dmg))
        self.game.skills.fusion(self)
        impact = attack - (attack * self.armor_impact())
        if 'Трансформация' in self.game.player.effects:
            impact *= 0.1
        self.hp -= round(impact)
        if self.hp > 0:
            if 'Ярость' in self.effects:
                if self.effects['Ярость'] is False:
                    if self.hp <= 160:
                        self.effects['Ярость'] = True
                        print(self.name, 'вошёл в состояние ярости')
                        self.mag_resist += 0.15
                        self.dmg += 10
        return round(impact)
    def take_mag_attack(self, mag_attack: int):
        if 'Мираж' in self.effects:
            if randint(0, 100) <= 30:
                print('Ваша атака попала по иллюзии и развеяла её')
                del self.effects['Мираж']
                return 0
        impact = (mag_attack * (1 + (self.game.player.amp_mag_dmg / 100))) * (1 - self.mag_resist)
        if 'Трансформация' in self.game.player.effects:
            impact *= 0.1
        self.hp -= round(impact)
        if self.hp > 0:
            if 'Ярость' in self.effects:
                if self.effects['Ярость'] is False:
                    if self.hp <= 160:
                        self.effects['Ярость'] = True
                        print(self.name, 'вошёл в состояние ярости')
                        self.mag_resist += 0.15
                        self.dmg += 10
        return round(impact)
