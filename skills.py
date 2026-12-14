from random import randint


class Skill:
    def __init__(self, game):
        self.game = game
        self.time_list = \
            [
                [3, 6], [4, 6], [5, 6], [0, 1], [0, 1], [0, 1], [None], [None], [None], [3, 6],
                [7, 3], [7, 3], [7, 3], [None], [None], [None], [None],
                [None], [None], [None], [2, 5], [3, 5], [4, 5], [5, 5]
            ]
        self.cost = 0

    # type = []
    # earth_list = []
    # water_list = []
    # fire_list = []
    # wind_list = []
    # lightning_list = []
    # life_list = []
    # matter_list = []
    # ice_list = []
    # destruction_list = []
    # light_list = []
    # dark_list = []
    # pure_list = []

    def new(self):
        print('\nВыберете аспект:')
        false_count = self.game.player.name_list[0:10].count(False)
        if false_count > 0:
            print('1                 Аспект Земли')
        false_count = self.game.player.name_list[10:16].count(False)
        if false_count > 0 and self.game.player.name_list[9]:
            print('2                 Аспект Воды')
        false_count = self.game.player.name_list[17:24].count(False)
        if false_count > 0 and self.game.player.name_list[9]:
            print('3                 Аспект Огня')
        match input():
            case '1':
                print('\nВыберете способность для изучения:')
                false_count = self.game.player.name_list[0:3].count(False)
                match false_count:
                    case 3:
                        print('1 - Каменная кожа. 1ур')
                    case 2:
                        print('1 - Каменная кожа. 2ур')
                    case 1:
                        print('1 - Каменная кожа. 3ур')
                    case 0:
                        pass
                false_count = self.game.player.name_list[3:6].count(False)
                match false_count:
                    case 3:
                        print('2 - Земляные шипы. 1ур')
                    case 2:
                        print('2 - Земляные шипы. 2ур')
                    case 1:
                        print('2 - Земляные шипы. 3ур')
                    case 0:
                        pass
                false_count = self.game.player.name_list[6:9].count(False)
                match false_count:
                    case 3:
                        print('3 - Инерционное гашение*. 1ур')
                    case 2:
                        print('3 - Инерционное гашение*. 2ур')
                    case 1:
                        print('3 - Инерционное гашение*. 3ур')
                    case 0:
                        pass
                if (self.game.player.name_list[0:9].count(False) <= 6) and (self.game.player.name_list[9] is False):
                    print('4 - !Гипоцентр')
                print('5 - ИНФО')
                print('0 - Назад')
                self.choose_skill('earth')
            case '2':
                print('\nВыберете способность для изучения:')
                false_count = self.game.player.name_list[10:13].count(False)
                match false_count:
                    case 3:
                        print('1 - Водный щит. 1ур')
                    case 2:
                        print('1 - Водный щит. 2ур')
                    case 1:
                        print('1 - Водный щит. 3ур')
                    case 0:
                        pass
                false_count = self.game.player.name_list[13:16].count(False)
                match false_count:
                    case 3:
                        print('2 - Конденсат*. 1ур')
                    case 2:
                        print('2 - Конденсат*. 2ур')
                    case 1:
                        print('2 - Конденсат*. 3ур')
                    case 0:
                        pass
                if (self.game.player.name_list[10:16].count(False) <= 3) and (self.game.player.name_list[16] is False):
                    print('3 - !Морские змеи*')
                print('5 - ИНФО')
                print('0 - Назад')
                self.choose_skill('water')
            case '3':
                print('\nВыберете способность для изучения:')
                false_count = self.game.player.name_list[17:20].count(False)
                match false_count:
                    case 3:
                        print('1 - Плавление*. 1ур')
                    case 2:
                        print('1 - Плавление*. 2ур')
                    case 1:
                        print('1 - Плавление*. 3ур')
                    case 0:
                        pass
                false_count = self.game.player.name_list[20:23].count(False)
                match false_count:
                    case 3:
                        print('2 - Поджиг. 1ур')
                    case 2:
                        print('2 - Поджиг. 2ур')
                    case 1:
                        print('2 - Поджиг. 3ур')
                    case 0:
                        pass
                if (self.game.player.name_list[17:23].count(False) <= 3) and (self.game.player.name_list[23] is False):
                    print('3 - !Огненный Аркан')
                print('5 - ИНФО')
                print('0 - Назад')
                self.choose_skill('fire')

    def choose_skill(self, aspect):
        choice = input()
        match aspect:
            case 'earth':
                match choice:
                    case '1':
                        false_count = self.game.player.name_list[0:3].count(False)
                        match false_count:
                            case 3:
                                self.game.player.name_list[0] = 'Каменная кожа. 1ур'
                            case 2:
                                self.game.player.name_list[1] = 'Каменная кожа. 2ур'
                            case 1:
                                self.game.player.name_list[2] = 'Каменная кожа. 3ур'
                            case 0:
                                pass
                    case '2':
                        false_count = self.game.player.name_list[3:6].count(False)
                        match false_count:
                            case 3:
                                self.game.player.name_list[3] = 'Земляные шипы. 1ур'
                            case 2:
                                self.game.player.name_list[4] = 'Земляные шипы. 2ур'
                            case 1:
                                self.game.player.name_list[5] = 'Земляные шипы. 3ур'
                            case 0:
                                pass
                    case '3':
                        false_count = self.game.player.name_list[6:9].count(False)
                        match false_count:
                            case 3:
                                self.game.player.name_list[6] = 'Инерционное гашение. 1ур'
                            case 2:
                                self.game.player.name_list[7] = 'Инерционное гашение. 2ур'
                            case 1:
                                self.game.player.name_list[8] = 'Инерционное гашение. 3ур'
                            case 0:
                                pass
                    case '4':
                        false_count = self.game.player.name_list[9:10].count(False)
                        match false_count:
                            case 1:
                                self.game.player.name_list[9] = 'Гипоцентр'
                            case 0:
                                pass
                    case '5':
                        print('\nКаменная кожа - одно из самых известных заклинаний, покрывающее вашу плоть камнем. '
                              '\nПрекрасно подходит как для слабозащищенных магов, так и для крепких воинов')
                        print('\nЗемляные шипы - девиант философии данного аспекта. Создает шипы прямо под противником '
                              'и пронзает его ими. \nБыстропроизносимое и не требующее особого мастерства. '
                              'Несмотря на свою простоту может стать хорошим подспорьем в схватке')
                        print('\nИнерционное гашение - древнее зачарование, призванное поглотить вражеские удары '
                              'многослойными песчаными структурами. \nНе требует маны для поддержания и '
                              'существует до тех пор, пока жив сам зачарователь')
                        if self.game.player.name_list[2] or self.game.player.name_list[5] or self.game.player.name_list[8]:
                            print('\nГипоцентр - Один из сильнейших представителей аспекта, воплощающее суть Земли.\n'
                                  'Приводя в движение земные породы, вы буквально выбиваете землю из под ног противника'
                                  ', отчего они начинают промахиваться и терпят урон')
                        print('\nВведите что-нибудь для возврата...')
                        input()
                        self.new()
                    case '0':
                        self.new()
            case 'water':
                match choice:
                    case '1':
                        false_count = self.game.player.name_list[10:13].count(False)
                        match false_count:
                            case 3:
                                self.game.player.name_list[10] = 'Водный щит. 1ур'
                            case 2:
                                self.game.player.name_list[11] = 'Водный щит. 2ур'
                            case 1:
                                self.game.player.name_list[12] = 'Водный щит. 3ур'
                            case 0:
                                pass
                    case '2':
                        false_count = self.game.player.name_list[13:16].count(False)
                        match false_count:
                            case 3:
                                self.game.player.name_list[13] = 'Конденсат. 1ур'
                            case 2:
                                self.game.player.name_list[14] = 'Конденсат. 2ур'
                            case 1:
                                self.game.player.name_list[15] = 'Конденсат. 3ур'
                            case 0:
                                pass
                    case '3':
                        false_count = self.game.player.name_list[16:17].count(False)
                        match false_count:
                            case 1:
                                self.game.player.name_list[16] = 'Морские змеи'
                            case 0:
                                pass
                    case '5':
                        print('\nВодный щит - заклинание, которым изначально пользовались инструктора \n'
                              'на магических дуэлях, чтобы соперники не сожгли друг-друга. \n'
                              'Но на Шестой войне ему нашли другое применение')
                        print('\nКонденсат - техника обратных потоков маны в теле, позволяющая использовать \n'
                              'отработанную ману повторно. Освоившие эту технику считаются гениями')
                        if self.game.player.name_list[12] or self.game.player.name_list[15]:
                            print('\nМорские змеи - вершина искусства аспекта Воды, проявляющая полноту манипуляции \n'
                                  'в призыве ручного морского змея. Хоть они и не сильны, но обладают разумом и \n'
                                  'набросятся на вас как только вы потеряете должную концентрацию')
                        print('\nВведите что-нибудь для возврата...')
                        input()
                        self.new()
                    case '0':
                        self.new()
            case 'fire':
                match choice:
                    case '1':
                        false_count = self.game.player.name_list[17:20].count(False)
                        match false_count:
                            case 3:
                                self.game.player.name_list[17] = 'Плавление. 1ур'
                            case 2:
                                self.game.player.name_list[18] = 'Плавление. 2ур'
                            case 1:
                                self.game.player.name_list[19] = 'Плавление. 3ур'
                            case 0:
                                pass
                    case '2':
                        false_count = self.game.player.name_list[20:23].count(False)
                        match false_count:
                            case 3:
                                self.game.player.name_list[20] = 'Поджиг. 1ур'
                            case 2:
                                self.game.player.name_list[21] = 'Поджиг. 2ур'
                            case 1:
                                self.game.player.name_list[22] = 'Поджиг. 3ур'
                            case 0:
                                pass
                    case '3':
                        false_count = self.game.player.name_list[23:24].count(False)
                        match false_count:
                            case 1:
                                self.game.player.name_list[23] = 'Огненный Аркан'
                            case 0:
                                pass
                    case '5':
                        print('\nПлавление - наполняет оружие термальной энергией, отчего оно начинает \n'
                              'разрушать броню соперника с каждым последующим ударом. Говорят, именно с помощью этого\n'
                              'заклинания Парлакс и расплавил Великие Врата крепости Дымогор')
                        print('\nПоджиг - пламенная ярость охватывает того, кого вы коснетесь своим оружием. \n'
                              'Во времена Седьмой войны этим заклинанием неизвестный убийца сжег дотла Короля Земли')
                        if self.game.player.name_list[19] or self.game.player.name_list[22]:
                            print('\nОгненный Аркан - очень мощное и опасное заклинание, взывающее к\n'
                                  'древнему Духу Огня, питающимся жизненными силами противника \n'
                                  'Кодекс Магов запрещает применять это заклинания')
                        print('\nВведите что-нибудь для возврата...')
                        input()
                        self.new()
                    case '0':
                        self.new()

    def mana_check(self, id_skill):
        match id_skill:
            case 0:
                self.cost = 20
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 1:
                self.cost = 30
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 2:
                self.cost = 40
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 3:
                self.cost = 15
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 4:
                self.cost = 30
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 5:
                self.cost = 45
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 9:
                self.cost = 120
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 10:
                self.cost = 80
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 11:
                self.cost = 80
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 12:
                self.cost = 80
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 20:
                self.cost = 30
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 21:
                self.cost = 30
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 22:
                self.cost = 30
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False
            case 23:
                self.cost = 90
                if self.game.player.mp >= self.cost:
                    return True
                else:
                    return False

    def stone_skin(self):
        false_count = self.game.player.name_list[0:3].count(False)
        match false_count:
            case 2:
                if self.mana_check(0):
                    self.game.player.mp -= self.cost
                    self.game.player.effects['Каменная кожа. 1ур'] = True
                    self.game.player.armor += 4
                    print('Вы покрыли себя камнем и затратили на это {0} маны'.format(self.cost))
                    return self.time_list[0]
                else:
                    print('Не получилось прочесть заклинание')
                    return False
            case 1:
                if self.mana_check(1):
                    self.game.player.mp -= self.cost
                    self.game.player.effects['Каменная кожа. 2ур'] = True
                    self.game.player.armor += 8
                    print('Вы покрыли себя камнем и затратили на это {0} маны'.format(self.cost))
                    return self.time_list[1]
                else:
                    print('Не получилось прочесть заклинание')
                    return False
            case 0:
                if self.mana_check(2):
                    self.game.player.mp -= self.cost
                    self.game.player.effects['Каменная кожа. 3ур'] = True
                    self.game.player.armor += 12
                    print('Вы покрыли себя камнем и затратили на это {0} маны'.format(self.cost))
                    return self.time_list[2]
                else:
                    print('Не получилось прочесть заклинание')
                    return False

    def earth_spike(self, enemy):
        false_count = self.game.player.name_list[3:6].count(False)
        match false_count:
            case 2:
                if self.mana_check(3):
                    self.game.player.mp -= self.cost
                    dmg = enemy.take_mag_attack(25)
                    print('Земляные пики разверзлись под противником и нанесли ему {1} урона. '
                          'Вы затратили на это {0} маны'.format(self.cost, dmg))
                    return self.time_list[3]
                else:
                    print('Не получилось прочесть заклинание')
                    return False
            case 1:
                if self.mana_check(4):
                    self.game.player.mp -= self.cost
                    dmg = enemy.take_mag_attack(40)
                    print('Земляные пики разверзлись под противником и нанесли ему {1} урона. '
                          'Вы затратили на это {0} маны'.format(self.cost, dmg))
                    return self.time_list[4]
                else:
                    print('Не получилось прочесть заклинание')
                    return False
            case 0:
                if self.mana_check(5):
                    self.game.player.mp -= self.cost
                    dmg = enemy.take_mag_attack(55)
                    print('Земляные пики разверзлись под противником и нанесли ему {1} урона. '
                          'Вы затратили на это {0} маны'.format(self.cost, dmg))
                    return self.time_list[5]
                else:
                    print('Не получилось прочесть заклинание')
                    return False

    def inertial_damping(self, attack):
        block = 0
        false_count = self.game.player.name_list[6:9].count(False)
        match false_count:
            case 2:
                if randint(0, 100) <= 30:
                    block = 8
                    print('Слои песка заблокировали {0} урона'.format(block))
            case 1:
                if randint(0, 100) <= 40:
                    block = 16
                    if attack > block:
                        print('Слои песка заблокировали {0} урона'.format(block))
                    else:
                        block = attack
                        print('Слои песка заблокировали все {0} урона'.format(block))
            case 0:
                if randint(0, 100) <= 50:
                    block = 24
                    if attack > block:
                        print('Слои песка заблокировали {0} урона'.format(block))
                    else:
                        block = attack
                        print('Слои песка заблокировали все {0} урона'.format(block))
        return block

    def gipocent(self, enemy):
        if self.game.player.name_list[9]:
            if self.mana_check(9):
                self.game.player.mp -= self.cost
                enemy.effects['Гипоцентр'] = True
                print('Земля вокруг задрожала и противник начал терять равновесие. '
                      'Вы затратили на это {0} маны'.format(self.cost))
                return self.time_list[9]
            else:
                print('Не получилось прочесть заклинание')
                return False

    def water_shield(self):
        false_count = self.game.player.name_list[10:13].count(False)
        match false_count:
            case 2:
                if self.mana_check(10):
                    self.game.player.mp -= self.cost
                    self.game.player.effects['Водный щит. 1ур'] = True
                    self.game.player.shield = 50 * (1 + self.game.player.amp_mag_dmg / 100)
                    print('Вы создали вокруг себя водную сферу и затратили на это {0} маны'.format(self.cost))
                    return self.time_list[10]
            case 1:
                if self.mana_check(11):
                    self.game.player.mp -= self.cost
                    self.game.player.effects['Водный щит. 2ур'] = True
                    self.game.player.shield = 100 * (1 + self.game.player.amp_mag_dmg / 100)
                    print('Вы создали вокруг себя водную сферу и затратили на это {0} маны'.format(self.cost))
                    return self.time_list[11]
            case 0:
                if self.mana_check(12):
                    self.game.player.mp -= self.cost
                    self.game.player.effects['Водный щит. 3ур'] = True
                    self.game.player.shield = 150 * (1 + self.game.player.amp_mag_dmg / 100)
                    print('Вы создали вокруг себя водную сферу и затратили на это {0} маны'.format(self.cost))
                    return self.time_list[12]

    def condensate(self):
        false_count = self.game.player.name_list[13:16].count(False)
        match false_count:
            case 2:
                if self.game.player.mp < self.game.player.max_mp:
                    condensate = self.game.player.max_mp * 0.05
                    if condensate > 100:
                        condensate = 100
                    self.game.player.mp += round(condensate)
                    if self.game.player.mp > self.game.player.max_mp:
                        self.game.player.mp = self.game.player.max_mp
                    print('Вы сконденсировали {0} маны'.format(round(condensate)))
            case 1:
                if self.game.player.mp < self.game.player.max_mp:
                    condensate = self.game.player.max_mp * 0.075
                    if condensate > 100:
                        condensate = 100
                    self.game.player.mp += round(condensate)
                    if self.game.player.mp > self.game.player.max_mp:
                        self.game.player.mp = self.game.player.max_mp
                    print('Вы сконденсировали {0} маны'.format(round(condensate)))
            case 0:
                if self.game.player.mp < self.game.player.max_mp:
                    condensate = self.game.player.max_mp * 0.1
                    if condensate > 100:
                        condensate = 100
                    self.game.player.mp += round(condensate)
                    if self.game.player.mp > self.game.player.max_mp:
                        self.game.player.mp = self.game.player.max_mp
                    print('Вы сконденсировали {0} маны'.format(round(condensate)))

    def sea_snakes(self, enemy):
        if self.game.player.name_list[16]:
            dmg = enemy.take_mag_attack(self.game.player.intellect * 0.5)
            enemy.mag_resist -= 0.01
            print('Морские змеи нанесли {0} урона. {1} стал чувствительнее к мане'.format(dmg, enemy.name))

    def fusion(self, enemy):
        false_count = self.game.player.name_list[17:20].count(False)
        match false_count:
            case 2:
                enemy.armor -= 0.5
            case 1:
                enemy.armor -= 1
            case 0:
                enemy.armor -= 1.5

    def burning(self, enemy):
        false_count = self.game.player.name_list[20:23].count(False)
        match false_count:
            case 2:
                if self.mana_check(20):
                    self.game.player.mp -= self.cost
                    print('Вы окутали своё оружие пламенной яростью и атаковали противника. '
                          'Вы затратили на это {0} маны'.format(self.cost))
                    print(enemy.name, 'получил', enemy.take_attack(self.game.player.dmg), 'урона')
                    enemy.effects['Поджиг. 1ур'] = True
                    return self.time_list[20]
            case 1:
                if self.mana_check(21):
                    self.game.player.mp -= self.cost
                    print('Вы окутали своё оружие пламенной яростью и атаковали противника. '
                          'Вы затратили на это {0} маны'.format(self.cost))
                    print(enemy.name, 'получил', enemy.take_attack(self.game.player.dmg), 'урона')
                    enemy.effects['Поджиг. 2ур'] = True
                    return self.time_list[21]
            case 0:
                if self.mana_check(22):
                    self.game.player.mp -= self.cost
                    print('Вы окутали своё оружие пламенной яростью и атаковали противника. '
                          'Вы затратили на это {0} маны'.format(self.cost))
                    print(enemy.name, 'получил', enemy.take_attack(self.game.player.dmg), 'урона')
                    enemy.effects['Поджиг. 3ур'] = True
                    return self.time_list[22]

    def fire_arcan(self, enemy):
        if self.mana_check(23):
            self.game.player.mp -= self.cost
            enemy.effects['Огненный Аркан'] = True
            print('Вы воззвали к древнему Духу Огня и {1}а пожрал живой огонь. '
                  'Дух забрал {0} маны'.format(self.cost, enemy.name))
            return self.time_list[23]

    def disspell(self, person, enemy, skill_id):
        match skill_id:
            case 0:
                del person.effects['Каменная кожа. 1ур']
                person.armor -= 4
            case 1:
                del person.effects['Каменная кожа. 2ур']
                person.armor -= 8
            case 2:
                del person.effects['Каменная кожа. 3ур']
                person.armor -= 12
            case 9:
                del enemy.effects['Гипоцентр']
            case 10:
                del person.effects['Водный щит. 1ур']
                person.shield = 0
            case 11:
                del person.effects['Водный щит. 2ур']
                person.shield = 0
            case 12:
                del person.effects['Водный щит. 3ур']
                person.shield = 0
            case 20:
                del enemy.effects['Поджиг. 1ур']
            case 21:
                del enemy.effects['Поджиг. 2ур']
            case 22:
                del enemy.effects['Поджиг. 3ур']
            case 23:
                del enemy.effects['Огненный Аркан']
