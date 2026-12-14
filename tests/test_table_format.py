import unittest

from table_format import simple_grid


class SimpleGridTests(unittest.TestCase):
    def test_formats_rows_and_empty_cells(self):
        rendered = simple_grid([
            ['Имя', 'Ada'],
            ['Уровень', None],
        ])

        self.assertEqual(
            rendered,
            '+---------+-----+\n'
            '| Имя     | Ada |\n'
            '+---------+-----+\n'
            '| Уровень |     |\n'
            '+---------+-----+',
        )

    def test_empty_table_is_empty(self):
        self.assertEqual(simple_grid([]), '')
