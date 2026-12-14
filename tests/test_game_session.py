import contextlib
import io
import unittest
from unittest.mock import patch

from game import Game


class GameSessionTests(unittest.TestCase):
    def create_game(self):
        with patch('builtins.input', return_value='TestHero'), contextlib.redirect_stdout(io.StringIO()):
            return Game()

    def test_artifacts_belong_to_their_game_session(self):
        first_game = self.create_game()
        second_game = self.create_game()

        with contextlib.redirect_stdout(io.StringIO()):
            first_game.artifacts.get_artefact('Гномий щит')

        self.assertTrue(first_game.artifacts.artefacts['Гномий щит'][1])
        self.assertFalse(second_game.artifacts.artefacts['Гномий щит'][1])
