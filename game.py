from artefacts import Artefact
from character import Character
from combat import CombatService
from enemy import Enemy
from scenarios import scenario_1, scenario_2, scenario_3, scenario_4, scenario_5, scenario_6
from skills import Skill


class Game:
    def __init__(self):
        self.ui_context = 'story'
        self.artifacts = Artefact()
        self.skills = Skill(self)
        self.player = Character(self)
        self.combat = CombatService(self)

    def create_enemy(self, name):
        return Enemy(name, self)

    def run(self):
        self.player.menu()
        for scenario in (scenario_1, scenario_2, scenario_3, scenario_4, scenario_5, scenario_6):
            self.ui_context = 'story'
            scenario(self)
