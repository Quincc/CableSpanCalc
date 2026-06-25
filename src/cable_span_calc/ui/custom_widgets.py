from kivy.graphics import Color, Line, Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput


COLORS = {
    "background": (0.965, 0.973, 0.984, 1),
    "surface": (1, 1, 1, 1),
    "surface_muted": (0.984, 0.988, 0.994, 1),
    "border": (0.855, 0.875, 0.906, 1),
    "text": (0.08, 0.12, 0.18, 1),
    "muted": (0.37, 0.43, 0.50, 1),
    "accent": (1.0, 0.36, 0.0, 1),
    "accent_soft": (1.0, 0.94, 0.89, 1),
    "success": (0.13, 0.58, 0.32, 1),
}


def apply_rect_background(widget, color=None, border_color=None, border_width=1):
    with widget.canvas.before:
        Color(*(color or COLORS["surface"]))
        widget._bg_rect = Rectangle(pos=widget.pos, size=widget.size)
        if border_color is not None:
            Color(*border_color)
            widget._border_line = Line(rectangle=(widget.x, widget.y, widget.width, widget.height), width=border_width)
        else:
            widget._border_line = None

    def update_rect(instance, *_):
        instance._bg_rect.pos = instance.pos
        instance._bg_rect.size = instance.size
        if instance._border_line is not None:
            instance._border_line.rectangle = (instance.x, instance.y, instance.width, instance.height)

    widget.bind(pos=update_rect, size=update_rect)


class Panel(BoxLayout):
    def __init__(self, title=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = [18, 14, 18, 18]
        self.spacing = 14
        self.size_hint_y = None
        self.bind(minimum_height=self.setter("height"))
        apply_rect_background(self, COLORS["surface"], COLORS["border"])
        if title:
            self.add_widget(SectionTitle(text=title))


class ToolbarButton(Button):
    def __init__(self, **kwargs):
        width = kwargs.pop("width", 138)
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.height = 44
        self.width = width
        self.font_size = "15sp"
        self.bold = True
        self.color = COLORS["text"]
        self.background_normal = ""
        self.background_down = ""
        self.background_color = COLORS["surface"]


class PrimaryButton(Button):
    def __init__(self, **kwargs):
        width = kwargs.pop("width", 250)
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.height = 52
        self.width = width
        self.font_size = "17sp"
        self.bold = True
        self.color = (1, 1, 1, 1)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = COLORS["accent"]


class SectionTitle(Label):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = 30
        self.halign = "left"
        self.valign = "middle"
        self.markup = True
        self.font_size = "16sp"
        self.bold = True
        self.color = COLORS["accent"]
        self.text_size = (None, None)
        self.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))


class BodyText(Label):
    def __init__(self, **kwargs):
        font_size = kwargs.pop("font_size", "14sp")
        color = kwargs.pop("color", COLORS["muted"])
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.halign = "left"
        self.valign = "top"
        self.font_size = font_size
        self.color = color
        self.text_size = (None, None)
        self.bind(texture_size=lambda instance, value: setattr(instance, "height", value[1] + 4))
        self.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))


class FieldLabel(Label):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = 24
        self.halign = "left"
        self.valign = "bottom"
        self.font_size = "14sp"
        self.color = COLORS["text"]
        self.text_size = (None, None)
        self.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))


class HighlightedTextInput(TextInput):
    def __init__(self, **kwargs):
        text = kwargs.pop("text", "1")
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = 42
        self.font_size = "15sp"
        self.cursor_color = COLORS["accent"]
        self.foreground_color = COLORS["text"]
        self.background_normal = ""
        self.background_active = ""
        self.background_color = (1, 1, 1, 1)
        self.padding = [12, 10, 12, 10]
        self.input_filter = "float"
        self.text = text
        apply_rect_background(self, COLORS["surface"], COLORS["border"])


class FieldBox(BoxLayout):
    def __init__(self, label, widget=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = 5
        self.size_hint_y = None
        self.height = 72
        self.add_widget(FieldLabel(text=label))
        self.input = widget or HighlightedTextInput()
        self.add_widget(self.input)


class CustomButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = 42
        self.halign = "left"
        self.valign = "middle"
        self.font_size = "15sp"
        self.color = COLORS["text"]
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (1, 1, 1, 1)
        self.text_size = (None, None)
        self.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width - 20, None)))
        apply_rect_background(self, COLORS["surface"], COLORS["border"])


class CustomDropDown(DropDown):
    def __init__(self, count, **kwargs):
        super().__init__(**kwargs)
        for i in range(count):
            btn = CustomButton(text=str(i + 1))
            btn.size_hint_y = None
            btn.height = 42
            btn.bind(on_release=lambda btn: self.select(btn.text))
            self.add_widget(btn)


class MetricCard(BoxLayout):
    def __init__(self, title, value="—", unit="", **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = [14, 12, 14, 12]
        self.spacing = 6
        self.size_hint_y = None
        self.height = 112
        apply_rect_background(self, COLORS["surface"], COLORS["border"])
        self.title_label = Label(
            text=title,
            size_hint_y=None,
            height=38,
            color=COLORS["muted"],
            font_size="13sp",
            halign="left",
            valign="top",
        )
        self.title_label.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))
        self.value_label = Label(
            text=str(value),
            size_hint_y=None,
            height=34,
            color=COLORS["text"],
            font_size="23sp",
            halign="left",
            valign="middle",
        )
        self.value_label.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))
        self.unit_label = Label(
            text=unit,
            size_hint_y=None,
            height=18,
            color=COLORS["muted"],
            font_size="12sp",
            halign="left",
            valign="top",
        )
        self.unit_label.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))
        self.add_widget(self.title_label)
        self.add_widget(self.value_label)
        self.add_widget(self.unit_label)

    def set_value(self, value):
        self.value_label.text = str(value)


def make_grid(cols=2, spacing=14):
    grid = GridLayout(cols=cols, spacing=spacing, size_hint_y=None)
    grid.bind(minimum_height=grid.setter("height"))
    return grid


class CustomLabel(BodyText):
    pass


class GenParamLabel(SectionTitle):
    pass


class BotLabel(BodyText):
    pass


class CustomBottonSerialization(ToolbarButton):
    pass


class FinalButton(PrimaryButton):
    def __init__(self, **kwargs):
        super().__init__(text="Рассчитать", **kwargs)


class RoundButton(ToolbarButton):
    pass
