from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.graphics import Color, Rectangle
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

from kivy.core.window import Window
from kivy.config import Config

from cable_span_calc.ui.interface_elements import MainLayout

Config.set('graphics', 'resizable', True)
Config.write()
Window.size = (1800, 1200)
Window.minimum_width = 1280
Window.minimum_height = 820
Window.clearcolor = (0.965, 0.973, 0.984, 1)
TextInput.background_normal = TextInput.background_active


class MyAppLayout(BoxLayout):
    def __init__(self, **kwargs):
        super(MyAppLayout, self).__init__(**kwargs)
        self.orientation = 'vertical'
        self.pos = (0, 0)
        s = self.MyScrollView(size_hint=(1, 1), bar_color=(1, .36, 0, 1))
        s.add_widget(MainLayout())
        self.add_widget(s)
        with self.canvas.before:
            Color(1, 1, 1, 1)  # Blue
            self.rect = Rectangle(size=self.size, pos=self.pos)

        self.bind(size=self._update_rect, pos=self._update_rect)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

    class MyScrollView(ScrollView):
        def on_scroll_y(self, instance, value):
            if value > 1:
                self.scroll_y = 1
            elif value < 0:
                self.scroll_y = 0


class MyApp(App):
    def build(self):
        return MyAppLayout()


def main():
    MyApp().run()


if __name__ == '__main__':
    main()
