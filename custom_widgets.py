from kivy.uix.dropdown import DropDown
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.graphics import Color, Rectangle, Line, Ellipse
from kivy.properties import ListProperty



class BoxWithBorder(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.spacing = 10
        with self.canvas.before:
            self.border_color = Color(1, 0.5, 0, 1)  # Оранжевая рамка
            self.border_line = Line(rectangle=(1200, self.y, 200, self.height), width=2)

        self.bind(pos=self.update_border, size=self.update_border)

    def update_border(self, *args):
        self.border_line.rectangle = (self.x, self.y, self.width, self.height)

class HighlightedTextInput(TextInput):
    def __init__(self, **kwargs):
        super(HighlightedTextInput, self).__init__(**kwargs)
        self.bind(focus=self.on_focus)
        self.font_size = '20'
        self.cursor_color = (0, 0, 0, 1)
        self.size_hint_y = None
        self.height = self.height/3
        self.halign = "left"
        self.valign = "center"
        self.size_hint = (.3, None)
        self.input_filter = 'float'
        self.text = '1'
        with self.canvas.before:   #Text
            Color(0, 0, 0, 1)
            self.rect = Rectangle(size=self.size, pos=self.pos)

    def on_focus(self, instance, value):
        self.canvas.after.clear()
        if value:
            self.text = ''
            with self.canvas.after:
                Color(1, 0.5, 0, 1)
                self.rect = Line(rectangle=(self.x, self.y, self.width, self.height), width=1.5)
            self.bind(pos=self.update_rect, size=self.update_rect)
        elif isinstance(value, str):
            self.text = 'Enter data'
            self.unbind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.rectangle = (self.x, self.y, self.width, self.height)


class CustomLabel(Label):
    def __init__(self, **kwargs):
        super(CustomLabel, self).__init__(**kwargs)
        self.size_hint_y = None
        self.halign = 'left'
        self.valign = 'bottom'
        self.text_size = (None, None)
        self.font_size = '20'
        self.bold = True
        self.height = self.height
        self.size_hint = (.5, None)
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
        self.valign = 'center'
        self.font_size = '24'
        self.size_hint_y = None
        self.height = 100
        self.size_hint_x = None
        self.width = 600
        self.color = (1, 1, 1, 1)
        self.text = 'Author: Maxim G.\nemail: golovchenko.work@gmail.com'
        self.bind(size=self.setter('text_size'))

        with self.canvas.before:
            Color(1, .5, 0, 1)
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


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


class RoundButton(Button):
    bg_color = ListProperty([1, 0.5, 0, 1])  # Оранжевый цвет по умолчанию

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_color = [0, 0, 0, 0]  # Прозрачный фон
        self.size_hint = (None, None)
        self.size = (100, 100)

        with self.canvas.before:
            self.color_instr = Color(rgba=self.bg_color)
            self.ellipse = Ellipse(pos=self.pos, size=self.size)

        self.bind(pos=self.update_shape, size=self.update_shape, bg_color=self.update_color)

    def update_shape(self, *args):
        self.ellipse.pos = self.pos
        self.ellipse.size = self.size

    def update_color(self, *args):
        self.color_instr.rgba = self.bg_color

class CustomButton(Button):
    def __init__(self, **kwargs):
        super(CustomButton, self).__init__(**kwargs)
        self.size_hint = (.5, None)
        self.halign = 'left'
        self.valign = 'center'
        self.height = self.height / 2
        self.color = (0, 0, 0, 1)
        self.font_size = "20"
        self.background_normal = ''
        self.bind(size=self.setter('text_size'))
        self.background_color = (1, 1, 1, 1)
        with self.canvas.before:
            Color(1, 0.5, 0, 1)
            self.rect = Line(rectangle=(self.x, self.y, self.width, self.height), width=1)
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.rectangle = (self.x, self.y, self.width, self.height)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

class CustomBottonSerialization(Button):
    def __init__(self, **kwargs):
        super(CustomBottonSerialization, self).__init__(**kwargs)
        self.size_hint = (.1, .3)
        self.font_size = '18sp'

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


class FinalButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text = 'Рассчитать параметры'
        self.font_size = '20sp'
        self.size_hint_y = None
        self.height = self.height
        self.size_hint_x = .15
        self.pos_hint = {'x': .37}