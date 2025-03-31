from kivy.uix.dropdown import DropDown
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, Line


class HighlightedTextInput(TextInput):
    def __init__(self, **kwargs):
        super(HighlightedTextInput, self).__init__(**kwargs)
        self.bind(focus=self.on_focus)
        self.font_size = '32'
        self.cursor_color = (0, 0, 0, 1)
        self.size_hint_y = None
        self.height = self.height/1.7
        self.halign = "left"
        self.valign = "center"
        self.size_hint = (.7, None)
        self.input_filter = 'float'
        self.text = '0'

    def on_focus(self, instance, value):
        self.canvas.after.clear()
        if value:
            with self.canvas.after:
                Color(1, 0.27, 0, 0.85)
                self.rect = Line(rectangle=(self.x, self.y, self.width, self.height), width=2)
            self.bind(pos=self.update_rect, size=self.update_rect)
        else:
            self.unbind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.rectangle = (self.x, self.y, self.width, self.height)


class CustomLabel(Label):
    def __init__(self, **kwargs):
        super(CustomLabel, self).__init__(**kwargs)
        self.size_hint_y = None
        self.halign = 'left'
        self.valign = 'center'
        self.text_size = (None, None)
        self.font_size = '32'
        self.bold = True
        self.height = self.height
        self.color = (0, 0, 0, 1)
        self.bind(size=self.setter('text_size'))

        with self.canvas.before:
            Color(1, 1, 1, 1)
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class BotLabel(Label):
    def __init__(self, **kwargs):
        super(BotLabel, self).__init__(**kwargs)
        self.halign = 'left'
        self.valign = 'top'
        self.font_size = '32'
        self.size_hint_y = None
        self.height = 300
        self.size_hint_x = None
        self.width = 600
        self.color = (1, 1, 1, 1)
        self.text = 'СПбГУТ-2024\nРоссия,Санкт-Петербург\n ул. Пр. Большевиков д.22, к.1\nAuthor: Maxim G.\nemail: maksim.golovchenko@gmail.com'
        self.bind(size=self.setter('text_size'))

        with self.canvas.before:
            Color(.4, .4, .4, 1)
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class CustomButton(Button):
    def __init__(self, **kwargs):
        super(CustomButton, self).__init__(**kwargs)
        self.size_hint = (.7, None)
        self.halign = 'left'
        self.valign = 'center'
        self.height = self.height / 1.7
        self.color = (0, 0, 0, 1)
        self.background_normal = ''
        self.bind(size=self.setter('text_size'))
        self.background_color = (.75, .75, .75, 1)
        with self.canvas.before:
            Color(0, 0, 0, 1)  # Черный цвет для обводки
            self.rect = Line(rectangle=(self.x, self.y, self.width, self.height), width=1.5)
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.rectangle = (self.x, self.y, self.width, self.height)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size


class CustomDropDown(DropDown):
    def __init__(self, count, **kwargs):
        super(CustomDropDown, self).__init__(**kwargs)
        for i in range(count):
            btn = CustomButton(text=str(i+1))
            btn.bind(on_release=lambda btn: self.select(btn.text))
            self.add_widget(btn)


class GenParamLabel(Label):
    def __init__(self, **kwargs):
        super(GenParamLabel, self).__init__(**kwargs)
        self.size_hint_y = None
        self.halign = 'left'
        self.valign = 'bottom'
        self.text_size = (None, None)
        self.font_size = '36'
        self.bold = True
        self.height = self.height
        self.color = (0, 0, 0, 1)
        self.bind(size=self.setter('text_size'))

        with self.canvas.before:
            Color(1, 1, 1, 1)
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class FinalButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text = 'Рассчитать параметры'
        self.font_size = '24sp'
        self.size_hint_y = None
        self.size_hint_x = .25
        self.pos_hint = {'x': .37}
        #self.padding = [300, 0, 0, 0]