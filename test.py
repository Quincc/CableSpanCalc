from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Line, Color, Bezier

class MyWidget(Widget):
    def __init__(self, **kwargs):
        super(MyWidget, self).__init__(**kwargs)
        with self.canvas:
            x = 100
            s = 100
            h = 500
            l = 400
            # Прямые линии
            Color(1, 0, 0, 1)  # Red color
            Line(points=[x, x, x, h], width=2)  # Line from (100, 100) to (200, 200)
            Line(points=[x + l, x, x + l, h], width=2)  # Another line from (200, 200) to (300, 100)

            # Линии с изгибом
            Color(0, 1, 0, 1)  # Green color
            Bezier(points=[x, h, 200, 400, 300, 300, 400, 400, 500, 500], segments=50, width=2)  # Bezier curve


class MyApp(App):
    def build(self):
        return MyWidget()

if __name__ == '__main__':
    MyApp().run()
