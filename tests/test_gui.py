import unittest

from gui import parse_choices


class GuiChoiceTests(unittest.TestCase):
    def test_parses_numbered_options_and_menu_labels(self):
        self.assertEqual(
            parse_choices(
                'Информация о персонаже: 1\n'
                '2. Отправиться в путь\n'
                '3 - Пойти в колизей\n'
            ),
            [
                ('Информация о персонаже', '1'),
                ('Отправиться в путь', '2'),
                ('Пойти в колизей', '3'),
            ],
        )
        self.assertEqual(parse_choices('Да: 1\nНет: 0\n'), [('Да', '1'), ('Нет', '0')])

    def test_ignores_duplicate_option_values(self):
        self.assertEqual(
            parse_choices('1. Первый вариант\n1. Повторный вариант\n0. Назад\n'),
            [('Первый вариант', '1'), ('Назад', '0')],
        )


if __name__ == '__main__':
    unittest.main()
