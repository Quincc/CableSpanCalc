from pathlib import Path

from kivy.uix.label import Label
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.graphics import Color, Rectangle
from kivy.uix.image import Image
from kivy.core.image import Image as CoreImage
from kivy.core.window import Window

from cable_span_calc import plotting
from cable_span_calc.cable import Cable
from cable_span_calc.ui import serializer as ser
from cable_span_calc.ui.custom_widgets import (
    BotLabel,
    CustomBottonSerialization,
    CustomButton,
    CustomDropDown,
    CustomLabel,
    FinalButton,
    GenParamLabel,
    HighlightedTextInput,
)


RESOURCE_DIR = Path(__file__).resolve().parents[1] / "resources"


def resource_path(filename):
    return str(RESOURCE_DIR / filename)


class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.bind(minimum_height=self.setter('height'))
        self.add_widget(self.HeadLayout())
        self.add_widget(self.CenterLayout())
        self.add_widget(self.BotLayout())


    class HeadLayout(AnchorLayout):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.size_hint_y = None
            self.height = 100
            self.padding = [0, 0, 0, 0]
            self.add_widget(self.info_label())
            with self.canvas.before:
                Color(1, .5, 0, 1)
                self.rect = Rectangle(size=self.size, pos=self.pos)

            self.bind(size=self._update_rect, pos=self._update_rect)

        def info_label(self):
            anc = AnchorLayout(anchor_x='right', anchor_y='center')
            img = Image(source=resource_path('sut_ogo.png'), fit_mode='fill', size_hint=(None, None), size=(300, 100))
            anc.add_widget(img)
            return anc

        def _update_rect(self, instance, value):
            self.rect.pos = instance.pos
            self.rect.size = instance.size


    class CenterLayout(BoxLayout):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.orientation = 'horizontal'
            self.size_hint_y = None
            self.bind(minimum_height=self.setter('height'))
            self.add_widget(self.LeftLayout())
            self.add_widget(self.BodyLayout())
            self.add_widget(self.RightLayout())


        class LeftLayout(BoxLayout):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.orientation = 'vertical'
                self.size_hint_y = None
                self.bind(minimum_height=self.setter('height'))
                self.size_hint_x = .1


        class RightLayout(BoxLayout):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.orientation = 'vertical'
                self.size_hint_y = None
                self.bind(minimum_height=self.setter('height'))
                self.size_hint_x = .1


        class BodyLayout(BoxLayout):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.cable = None
                self.spacing = 10
                self.orientation = 'vertical'
                self.size_hint_y = None
                self.bind(minimum_height=self.setter('height'))
                self.add_widget(self.HeadingLayout())
                self.param_layout = self.ParamLayout()
                self.add_widget(self.param_layout)
                self.a = FinalButton()
                self.a.bind(on_press=self.on_button_press)
                self.grid_output_layout = None
                self.graph_anchor_layout = None
                self.graph = None
                self.add_widget(self.a)

            def on_button_press(self, instance):
                list_p = []
                for item in self.param_layout.list_param1:
                    if type(item) is HighlightedTextInput:
                        list_p.append(float(item.text))
                for item in self.param_layout.list_param2:
                    if isinstance(item, (HighlightedTextInput, CustomButton)):
                        try:
                            res = float(item.text)
                            list_p.append(res)
                        except ValueError:
                            list_p.append(1)
                self.cable = Cable(*list_p)
                self.cable.calc_method()
                if self.grid_output_layout is not None:
                    self.remove_widget(self.grid_output_layout)
                    self.remove_widget(self.graph_anchor_layout)
                    #self.remove_widget(self.bot)
                    self.output_layout()
                    #self.add_widget(self.bot)
                else:
                    #self.remove_widget(self.bot)
                    self.output_layout()
                    #self.add_widget(self.bot)

            def output_layout(self):
                grid = GridLayout(cols=2, size_hint_y=None)
                grid.padding = [300, 0, 0, 0]
                grid.bind(minimum_height=grid.setter('height'))
                ecab_lab = CustomLabel(text='Модуль упргуости, Eкаб = ' + str(self.cable.Ecab))
                scab_lab = CustomLabel(text='Сечение кабеля Sкаб = ' + str(self.cable.Scab))
                mdrn_lab = CustomLabel(text='МДРН = ' + str(self.cable.MDRN))
                edop_lab = CustomLabel(text='Максимально допустимое удлинение кабеля = ' + str(self.cable.e_dop))
                s_lab = CustomLabel(text='Стрела провиса = ' + str(self.cable.S))
                l_lab = CustomLabel(text='Длина подвешенного кабеля = ' + str(self.cable.L_cab))
                w_ice_lab = CustomLabel(
                    text='Вес кабеля при воздействии максимального гололеда = ' + str(self.cable.Weight_ice))
                w_wind = CustomLabel(text='Ветровая нагрузка на кабель при гололеде = ' + str(self.cable.Weight_wind))
                list1 = [ecab_lab, scab_lab, mdrn_lab, edop_lab, s_lab, l_lab, w_ice_lab, w_wind]
                for item in list1:
                    grid.add_widget(item)
                self.grid_output_layout = grid
                self.add_widget(self.grid_output_layout)
                self.graph_anchor_layout = AnchorLayout(size_hint=(None, None), anchor_x='center', anchor_y='center', size=(min(900, Window.width), min(600, Window.height)))
                buf = plotting.generate_span_plot(self.cable.L, self.cable.height, self.cable.S)  # это BytesIO с PNG

                # Загружаем как текстуру
                core_image = CoreImage(buf, ext="png")
                self.graph = Image(texture=core_image.texture, allow_stretch=True, keep_ratio=True, size_hint=(1, 1))
                self.graph_anchor_layout.add_widget(self.graph)
                self.add_widget(self.graph_anchor_layout)


            class HeadingLayout(BoxLayout):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    # self.pos_hint = {'center_x': .5, 'center_y': 0}
                    self.padding = [0, 0, 0, 0]
                    self.size_hint_y = None
                    self.bind(minimum_height=self.setter('height'))
                    self.spacing = 50
                    self.orientation = 'vertical'

                    a = Label(text='[b]Calculation of loads on supports[/b]', markup=True, text_size=(None, None),
                              halign='left', valign='center', font_size='60', size_hint_y=None, color=(0, 0, 0, 1))
                    a.bind(size=lambda *args: setattr(a, 'text_size', (a.width, None)))
                    a1 = Label(
                        text='This configurator is designed to calculate additional mechanical loads on the supports, '
                             'which occur when the WOK is suspended. \nThe calculation is performed according to PUE-7.', markup=True,
                        text_size=(None, None), halign='left', valign='top', font_size='28', size_hint_y=None,
                        color=(0, 0, 0, 1))
                    a1.bind(size=lambda *args: setattr(a1, 'text_size', (a1.width, None)))
                    self.add_widget(a)
                    self.add_widget(a1)
                    with self.canvas.before:
                        Color(1, 1, 1, 1)  # White
                        self.rect = Rectangle(size=self.size, pos=self.pos)

                    self.bind(size=self._update_rect, pos=self._update_rect)

                def _update_rect(self, instance, value):
                    self.rect.pos = instance.pos
                    self.rect.size = instance.size


            class ParamLayout(BoxLayout):
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)
                    self.list_param1 = None
                    self.list_param2 = None
                    self.data = {}
                    self.ser = None
                    self.param_widgets = {}
                    self.padding = [0, 0, 0, 0]
                    self.orientation = 'vertical'
                    self.spacing = 0
                    self.size_hint_y = None
                    self.bind(minimum_height=self.setter('height'))

                    head = BoxLayout(orientation='horizontal', size_hint_y=None, spacing=10)
                    head.bind(minimum_height=head.setter('height'))
                    gen = GenParamLabel(text='[b]Основные параметры[/b]', font_size='24', markup=True)
                    ser_but = CustomBottonSerialization(
                        text="Save",
                        on_release=lambda *_: ser.open_save_popup(self.collect_data()),
                    )

                    deser_but = CustomBottonSerialization(text="Open", on_release=lambda *_: ser.open_load_popup(self.load_and_draw))

                    head.add_widget(gen)
                    head.add_widget(ser_but)
                    head.add_widget(deser_but)
                    self.add_widget(head)
                    self.add_widget(self.param1())
                    gen2 = GenParamLabel(text='[b]Environmental parameters[/b]', font_size='24', markup=True)
                    self.add_widget(gen2)
                    self.add_widget(self.param2())


                def param1(self):
                    grid = GridLayout(cols=2, size_hint_y=None)
                    grid.bind(minimum_height=grid.setter('height'))
                    m_lab = CustomLabel(text='Масса кабеля:')
                    m_input = HighlightedTextInput()
                    dcab_lab = CustomLabel(text="Внешний диаметр кабеля:")
                    dcab_input = HighlightedTextInput()
                    hcab_lab = CustomLabel(text="Высота подвеса кабеля:")
                    hcab_input = HighlightedTextInput()
                    rcab_lab = CustomLabel(text="Радиус скрутки:")
                    rcab_input = HighlightedTextInput()
                    scab_lab = CustomLabel(text="Шаг скрутки:")
                    scab_input = HighlightedTextInput()
                    r_delta_lab = CustomLabel(text="Зазор между оптическим волокном и внутренней стенкой модуля:")
                    r_delta_input = HighlightedTextInput()
                    eizb_lab = CustomLabel(text='Избыточная длина волокна в модуле:')
                    eizb_input = HighlightedTextInput()
                    eov_lab = CustomLabel(text='Максимально допустимое удлинение оптического волокна:')
                    eov_input = HighlightedTextInput()
                    dscr_lab = CustomLabel(text='Диаметр по скрутке:')
                    dscr_input = HighlightedTextInput()
                    hint_lab = CustomLabel(text='Толщина промежуточной оболочки(при ее наличии):')
                    hint_input = HighlightedTextInput()
                    hout_lab = CustomLabel(text='Толщина наружной оболочки:')
                    hout_input = HighlightedTextInput()
                    hthr_lab = CustomLabel(text='Толщина слоя силовых нитей:')
                    hthr_input = HighlightedTextInput()
                    e_ost_lab = CustomLabel(text='Остаточное удлинение кабеля:')
                    e_ost_input = HighlightedTextInput()
                    l_lab = CustomLabel(text='Расстояние между опорами:')
                    l_input = HighlightedTextInput()
                    self.list_param1 = [m_lab, m_input, dcab_lab, dcab_input, hcab_lab, hcab_input, rcab_lab,
                                        rcab_input,
                                        scab_lab, scab_input, r_delta_lab,
                                        r_delta_input, eizb_lab, eizb_input, eov_lab, eov_input, dscr_lab, dscr_input,
                                        hint_lab,
                                        hint_input, hout_lab, hout_input, hthr_lab, hthr_input, e_ost_lab, e_ost_input,
                                        l_lab, l_input]
                    self.param_gen(self.list_param1, grid)
                    self.param_widgets.update({
                        "m": m_input,
                        "dcab": dcab_input,
                        "hcab": hcab_input,
                        "rcab": rcab_input,
                        "scab": scab_input,
                        "r_delta": r_delta_input,
                        "eizb": eizb_input,
                        "eov": eov_input,
                        "dscr": dscr_input,
                        "hint_input": hint_input,
                        "hout_input": hout_input,
                        "hthr_input": hthr_input,
                        "e_ost_input": e_ost_input,
                        "l_input": l_input
                    })
                    return grid

                def param2(self):
                    grid = GridLayout(cols=2, size_hint_y=None, spacing=5)
                    grid.bind(minimum_height=grid.setter('height'))
                    wind_lab = CustomLabel(text="Район по ветру:")
                    wind_b = CustomButton(text='Выберите район по ветру')
                    wind_drop = CustomDropDown(7)
                    wind_b.bind(on_release=wind_drop.open)
                    wind_drop.bind(on_select=lambda instance, x: setattr(wind_b, 'text', x))
                    ice_lab = CustomLabel(text="Район по гололеду:")
                    ice_b = CustomButton(text='Выберите район гололеду')
                    ice_drop = CustomDropDown(7)
                    ice_b.bind(on_release=ice_drop.open)
                    ice_drop.bind(on_select=lambda instance, x: setattr(ice_b, 'text', x))
                    area_lab = CustomLabel(text="Тип местности:")
                    area_b = CustomButton(text='Выберите тип местности')
                    area_drop = CustomDropDown(3)
                    area_b.bind(on_release=area_drop.open)
                    area_drop.bind(on_select=lambda instance, x: setattr(area_b, 'text', x))
                    self.list_param2 = [wind_lab, wind_b, ice_lab, ice_b, area_lab, area_b]
                    self.param_widgets.update({
                        "area_wind": wind_b,
                        "area_ice": ice_b,
                        "type_area": area_b,
                    })
                    self.param_gen(self.list_param2, grid)
                    return grid

                def collect_data(self):
                    self.data = {
                        key: widget.text
                        for key, widget in self.param_widgets.items()
                    }
                    return self.data

                def load_and_draw(self, data):
                    for key, value in data.items():
                        widget = self.param_widgets.get(key)
                        if widget is not None:
                            widget.text = str(value)

                @staticmethod
                def param_gen(param_list, grid):
                    for i in range(0, len(param_list), 2):
                        box = BoxLayout(orientation='vertical', size_hint_y=None, spacing = 10)
                        box.bind(minimum_height=box.setter('height'))
                        box.add_widget(param_list[i])
                        box.add_widget(param_list[i + 1])
                        grid.add_widget(box)
                    return grid

    class BotLayout(AnchorLayout):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.size_hint_y = None
            self.height = 100
            self.add_widget(self.info_label())
            self.add_widget(self.img_label())
            with self.canvas.before:
                Color(1, .5, 0, 1)
                self.rect = Rectangle(size=self.size, pos=self.pos)

            self.bind(size=self._update_rect, pos=self._update_rect)

        @staticmethod
        def info_label():
            anc = AnchorLayout(anchor_x='right', anchor_y='top')
            anc.padding = [0, 0, 0, 0]
            lab = BotLabel()
            anc.add_widget(lab)
            return anc

        def img_label(self):
            anc = AnchorLayout(anchor_x='left', anchor_y='top')
            self.size_hint_y = None
            self.height = 100
            anc.padding = [100, 0, 0, 0]
            img = Image(source=resource_path('sut_ogo.png'), fit_mode='fill', size_hint=(None, None), size=(200, 100))
            anc.add_widget(img)
            return anc

        def _update_rect(self, instance, value):
            self.rect.pos = instance.pos
            self.rect.size = instance.size
