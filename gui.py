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
        self.status = tk.Text(status_frame, wrap='word', height=12, state='disabled',
                              background='#f3f5f7', font=('TkDefaultFont', 10))
        self.status.pack(fill='both', expand=True)

        actions_frame = ttk.LabelFrame(self.root, text='Действия', padding=8)
        actions_frame.grid(row=2, column=0, columnspan=2, sticky='ew', padx=8, pady=(4, 8))
        self.prompt = ttk.Label(actions_frame, text='Запуск игры…')
        self.prompt.pack(anchor='w', pady=(0, 6))
        self.buttons = ttk.Frame(actions_frame)
        self.buttons.pack(fill='x')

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
                target = {
                    'combat': self.combat,
                    'menu': self.menu,
                    'character': self.menu,
                    'story': self.story,
                }.get(context, self.story)
                self._append(target, text)
            elif event[0] == 'input':
                _, prompt, choices = event
                self._show_input(prompt, choices)
        self.root.after(40, self._drain_events)

    def _show_input(self, prompt, choices):
        self.prompt.configure(text=prompt.strip() or 'Выберите действие')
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
            self.events.put(('input', pending, choices))
            self.condition.wait_for(lambda: not self.waiting_for_input)
            return self.input_result

    def _refresh_status(self):
        if self.game:
            player = self.game.player
            lines = [
                player.name,
                f'Уровень: {player.lvl}    Очки: {player.points}',
                f'Здоровье: {player.hp}/{player.max_hp}',
                f'Мана: {player.mp}/{player.max_mp}    Щит: {player.shield}',
                f'Урон: {player.dmg}    Броня: {round(player.armor, 1)}',
                f'Сила: {player.strength}    Ловкость: {player.agility}',
                f'Интеллект: {player.intellect}',
                f'Эффекты: {", ".join(player.print_effects()) or "нет"}',
                f'Умения: {", ".join(player.print_skills()) or "нет"}',
            ]
            status = '\n'.join(lines)
            self.status.configure(state='normal')
            self.status.delete('1.0', 'end')
            self.status.insert('1.0', status)
            self.status.configure(state='disabled')
        self.root.after(500, self._refresh_status)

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
