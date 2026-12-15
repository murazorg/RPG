import builtins
import contextlib
import queue
import re
import threading
import tkinter as tk
from tkinter import ttk
import traceback

from game import Game


def parse_choices(text):
    choices = []
    patterns = (
        re.compile(r'^\s*(\d+)\s*[.)-]\s*(.+?)\s*$'),
        re.compile(r'^\s*(\d+)\s+(.+?)\s*$'),
        re.compile(r'^\s*(.+?)\s*:\s*(\d+)\s*$'),
    )
    for line in text.splitlines():
        for pattern in patterns:
            match = pattern.match(line)
            if match:
                first, second = match.groups()
                if first.isdigit():
                    value, label = first, second
                else:
                    label, value = first, second
                if not any(existing_value == value for _, existing_value in choices):
                    choices.append((label.strip(), value))
                break
    return choices


def inventory_contents(artifacts):
    equipped = []
    backpack = []
    for name, details in artifacts.artefacts.items():
        slot, collected, worn, item_id = details
        if not collected:
            continue
        item = (item_id, name, slot)
        (equipped if worn else backpack).append(item)
    return equipped, backpack


class GameOutput:
    def __init__(self, events, context):
        self.events = events
        self.context = context
        self.pending = ''

    def write(self, text):
        if text:
            self.pending += text
            self.events.put(('output', self.context(), text))
        return len(text)

    def flush(self):
        pass

    def take_pending(self):
        pending, self.pending = self.pending, ''
        return pending


class GameUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('RPG — приключение')
        self.root.geometry('1180x760')
        self.events = queue.Queue()
        self.condition = threading.Condition()
        self.input_result = None
        self.waiting_for_input = False
        self.game = None
        self.output = GameOutput(self.events, self.get_context)
        self._create_layout()
        self.root.protocol('WM_DELETE_WINDOW', self.close)
        self.root.after(40, self._drain_events)
        self.root.after(500, self._refresh_status)

    def get_context(self):
        return self.game.ui_context if self.game else 'story'

    def _create_layout(self):
        self.root.columnconfigure(0, weight=3)
        self.root.columnconfigure(1, weight=2)
        self.root.rowconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        self.root.rowconfigure(2, weight=0)

        self.story = self._create_log_panel('Повествование', 0, 0)
        self.combat = self._create_log_panel('Ход боя', 1, 0)
        self.menu = self._create_log_panel('Главное меню', 0, 1)

        status_frame = ttk.LabelFrame(self.root, text='Состояние персонажа', padding=8)
        status_frame.grid(row=1, column=1, sticky='nsew', padx=(4, 8), pady=4)
        for column in range(4):
            status_frame.columnconfigure(column, weight=1)
        self.status_name = ttk.Label(status_frame, text='Персонаж', font=('TkDefaultFont', 12, 'bold'))
        self.status_name.grid(row=0, column=0, columnspan=4, sticky='w', pady=(0, 6))
        self.status_values = {}
        metrics = (
            ('Уровень', 'Уровень'), ('Опыт', 'Опыт'), ('Очки', 'Очки'),
            ('Здоровье', 'Здоровье'), ('Мана', 'Мана'), ('Щит', 'Щит'),
            ('Урон', 'Урон'), ('Броня', 'Броня'), ('Сила', 'Сила'),
            ('Ловкость', 'Ловкость'), ('Интеллект', 'Интеллект'),
            ('Сопротивление магии', 'Сопр. магии'), ('Усиление магии', 'Усил. магии'),
        )
        for index, (key, title) in enumerate(metrics):
            row = 1 + index // 2
            column = (index % 2) * 2
            cell = ttk.LabelFrame(status_frame, text=title, padding=(5, 2))
            cell.grid(row=row, column=column, columnspan=2, sticky='nsew', padx=2, pady=2)
            value = ttk.Label(cell, text='—', anchor='center', font=('TkDefaultFont', 10, 'bold'))
            value.pack(fill='x')
            self.status_values[key] = value
        status_row = 1 + (len(metrics) + 1) // 2
        for key, title in (('Эффекты', 'Активные эффекты'), ('Умения', 'Изученные умения')):
            cell = ttk.LabelFrame(status_frame, text=title, padding=(5, 2))
            cell.grid(row=status_row, column=0, columnspan=4, sticky='ew', padx=2, pady=2)
            value = ttk.Label(cell, text='—', anchor='w', wraplength=300)
            value.pack(fill='x')
            self.status_values[key] = value
            status_row += 1

        actions_frame = ttk.LabelFrame(self.root, text='Действия', padding=8)
        actions_frame.grid(row=2, column=0, columnspan=2, sticky='ew', padx=8, pady=(4, 8))
        self.prompt = ttk.Label(actions_frame, text='Запуск игры…')
        self.prompt.pack(anchor='w', pady=(0, 6))
        action_bar = ttk.Frame(actions_frame)
        action_bar.pack(fill='x')
        self.buttons = ttk.Frame(action_bar)
        self.buttons.pack(side='left', fill='x', expand=True)
        self.inventory_button = ttk.Button(action_bar, text='Инвентарь', command=self._show_inventory)
        self.inventory_button.pack(side='right', padx=(8, 0))

    def _create_log_panel(self, title, row, column):
        frame = ttk.LabelFrame(self.root, text=title, padding=6)
        frame.grid(row=row, column=column, sticky='nsew', padx=4, pady=4)
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)
        text = tk.Text(frame, wrap='word', state='disabled', font=('TkDefaultFont', 10))
        scrollbar = ttk.Scrollbar(frame, orient='vertical', command=text.yview)
        text.configure(yscrollcommand=scrollbar.set)
        text.grid(row=0, column=0, sticky='nsew')
        scrollbar.grid(row=0, column=1, sticky='ns')
        return text

    def _append(self, widget, text):
        widget.configure(state='normal')
        widget.insert('end', text)
        widget.see('end')
        widget.configure(state='disabled')

    def _drain_events(self):
        while True:
            try:
                event = self.events.get_nowait()
            except queue.Empty:
                break
            if event[0] == 'output':
                _, context, text = event
                if context in ('menu', 'character'):
                    continue
                target = {
                    'combat': self.combat,
                    'story': self.story,
                }.get(context, self.story)
                self._append(target, text)
            elif event[0] == 'input':
                _, context, prompt, choices = event
                self._show_input(context, prompt, choices)
        self.root.after(40, self._drain_events)

    def _show_input(self, context, prompt, choices):
        display_prompt = '\n'.join(
            line for line in prompt.splitlines()
            if not parse_choices(line)
        ).strip()
        if context == 'menu':
            self._set_text(self.menu, 'Действия доступны кнопками в нижней панели.')
        self.prompt.configure(text=display_prompt or 'Выберите действие')
        for child in self.buttons.winfo_children():
            child.destroy()

        if choices:
            for label, value in choices:
                ttk.Button(
                    self.buttons, text=label, command=lambda answer=value: self._answer(answer)
                ).pack(side='left', padx=3, pady=2)
            return

        if 'имя' in prompt.lower():
            entry = ttk.Entry(self.buttons, width=32)
            entry.pack(side='left', padx=(0, 6))
            entry.focus_set()
            ttk.Button(self.buttons, text='Продолжить',
                       command=lambda: self._answer(entry.get())).pack(side='left')
            entry.bind('<Return>', lambda _event: self._answer(entry.get()))
            return

        if 'номер предмета' in prompt.lower() and self.game:
            items = [
                (name, details) for name, details in self.game.artifacts.artefacts.items()
                if details[1]
            ]
            for name, details in items:
                state = ' (снять)' if details[2] else ''
                ttk.Button(
                    self.buttons, text=f'{details[3]}. {name}{state}',
                    command=lambda item_id=details[3]: self._answer(str(item_id))
                ).pack(side='left', padx=3, pady=2)
            if not items:
                ttk.Button(self.buttons, text='Назад',
                           command=lambda: self._answer('0')).pack(side='left')
            return

        ttk.Button(self.buttons, text='Продолжить',
                   command=lambda: self._answer('')).pack(side='left')

    def _answer(self, answer):
        with self.condition:
            if not self.waiting_for_input:
                return
            self.input_result = answer
            self.waiting_for_input = False
            self.condition.notify()
        for child in self.buttons.winfo_children():
            child.destroy()

    def read_input(self, prompt=''):
        pending = self.output.take_pending()
        choices = parse_choices(pending)
        lowered = pending.lower()
        if 'номер предмета' in lowered and self.game:
            choices = []
        with self.condition:
            self.waiting_for_input = True
            self.input_result = None
            self.events.put(('input', self.get_context(), pending, choices))
            self.condition.wait_for(lambda: not self.waiting_for_input)
            return self.input_result

    def _refresh_status(self):
        if self.game:
            player = self.game.player
            values = {
                'Уровень': player.lvl,
                'Опыт': player.exp,
                'Очки': player.points,
                'Здоровье': f'{player.hp}/{player.max_hp}',
                'Мана': f'{player.mp}/{player.max_mp}',
                'Щит': player.shield,
                'Урон': player.dmg,
                'Броня': round(player.armor, 1),
                'Сила': player.strength,
                'Ловкость': player.agility,
                'Интеллект': player.intellect,
                'Сопротивление магии': f'{round(player.mag_resist * 100, 1)}%',
                'Усиление магии': f'{round(player.amp_mag_dmg, 1)}%',
                'Эффекты': ', '.join(player.print_effects()) or 'Нет',
                'Умения': ', '.join(player.print_skills()) or 'Нет',
            }
            self.status_name.configure(text=player.name)
            for key, value in values.items():
                self.status_values[key].configure(text=str(value))
        self.root.after(500, self._refresh_status)

    def _set_text(self, widget, text):
        widget.configure(state='normal')
        widget.delete('1.0', 'end')
        widget.insert('1.0', text)
        widget.configure(state='disabled')

    def _show_inventory(self):
        if not self.game:
            return
        window = tk.Toplevel(self.root)
        window.title('Инвентарь')
        window.geometry('620x360')
        window.transient(self.root)
        window.columnconfigure(0, weight=1)
        window.columnconfigure(1, weight=1)
        window.rowconfigure(0, weight=1)
        equipped, backpack = inventory_contents(self.game.artifacts)
        self._create_inventory_list(window, 'Экипировано', equipped, 0)
        self._create_inventory_list(window, 'В рюкзаке', backpack, 1)

    def _create_inventory_list(self, parent, title, items, column):
        frame = ttk.LabelFrame(parent, text=f'{title} ({len(items)})', padding=6)
        frame.grid(row=0, column=column, sticky='nsew', padx=6, pady=6)
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)
        table = ttk.Treeview(frame, columns=('name', 'slot'), show='headings', height=10)
        table.heading('name', text='Предмет')
        table.heading('slot', text='Слот')
        table.column('name', width=180)
        table.column('slot', width=110)
        table.grid(row=0, column=0, sticky='nsew')
        scrollbar = ttk.Scrollbar(frame, orient='vertical', command=table.yview)
        scrollbar.grid(row=0, column=1, sticky='ns')
        table.configure(yscrollcommand=scrollbar.set)
        for _, name, slot in items:
            table.insert('', 'end', values=(name, slot))
        if not items:
            table.insert('', 'end', values=('Пусто', ''))

    def _run_game(self):
        original_input = builtins.input
        builtins.input = self.read_input
        try:
            with contextlib.redirect_stdout(self.output):
                self.game = Game()
                self.game.run()
        except Exception as error:
            self.events.put(('output', 'story', f'\nОшибка игры: {error}\n{traceback.format_exc()}\n'))
        finally:
            builtins.input = original_input
            self.events.put(('output', 'story', '\nИгра завершена.\n'))

    def close(self):
        with self.condition:
            if self.waiting_for_input:
                self.input_result = ''
                self.waiting_for_input = False
                self.condition.notify()
        self.root.destroy()

    def run(self):
        threading.Thread(target=self._run_game, daemon=True).start()
        self.root.mainloop()


if __name__ == '__main__':
    GameUI().run()
