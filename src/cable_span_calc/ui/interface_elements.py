from pathlib import Path

from kivy.core.image import Image as CoreImage
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label

from cable_span_calc import plotting
from cable_span_calc.cable import Cable
from cable_span_calc.ui import serializer as ser
from cable_span_calc.ui.custom_widgets import (
    BodyText,
    COLORS,
    CustomButton,
    CustomBottonSerialization,
    CustomDropDown,
    FieldBox,
    HighlightedTextInput,
    MetricCard,
    Panel,
    PrimaryButton,
    SectionTitle,
    ToolbarButton,
    apply_rect_background,
    make_grid,
)


RESOURCE_DIR = Path(__file__).resolve().parents[1] / "resources"


def resource_path(filename):
    return str(RESOURCE_DIR / filename)


def fmt(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ")


class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.size_hint_y = None
        self.spacing = 0
        self.bind(minimum_height=self.setter("height"))
        apply_rect_background(self, COLORS["background"])
        self.add_widget(HeaderBar())
        self.body = Workbench()
        self.add_widget(self.body)


class HeaderBar(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.size_hint_y = None
        self.height = 92
        self.padding = [24, 12, 24, 12]
        self.spacing = 18
        apply_rect_background(self, COLORS["surface"], COLORS["border"])

        logo = Image(source=resource_path("sut_black.png"), fit_mode="contain", size_hint=(None, 1), width=210)
        self.add_widget(logo)

        title_box = BoxLayout(orientation="vertical", spacing=4)
        title = Label(
            text="[b]CableSpanCalc[/b]",
            markup=True,
            color=COLORS["text"],
            font_size="28sp",
            halign="left",
            valign="bottom",
            size_hint_y=None,
            height=38,
        )
        subtitle = Label(
            text="Расчет подвеса оптического кабеля по ПУЭ-7",
            color=COLORS["muted"],
            font_size="15sp",
            halign="left",
            valign="top",
            size_hint_y=None,
            height=24,
        )
        for item in (title, subtitle):
            item.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))
            title_box.add_widget(item)
        self.add_widget(title_box)

        actions = BoxLayout(orientation="horizontal", size_hint=(None, None), height=44, width=430, spacing=10)
        actions.add_widget(ToolbarButton(text="Открыть", width=132, on_release=lambda *_: None))
        actions.add_widget(ToolbarButton(text="Сохранить", width=142, on_release=lambda *_: None))
        actions.add_widget(ToolbarButton(text="О проекте", width=132, on_release=lambda *_: None))
        self.add_widget(actions)


class Workbench(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.spacing = 18
        self.padding = [20, 18, 20, 18]
        self.size_hint_y = None
        self.bind(minimum_height=self.setter("height"))
        self.form_panel = InputPanel(on_calculate=self.calculate)
        self.results_panel = ResultsPanel()
        self.add_widget(self.form_panel)
        self.add_widget(self.results_panel)
        self.calculate()

    def calculate(self):
        values = self.form_panel.values()
        cable = Cable(*values)
        cable.calc_method()
        self.results_panel.render(cable)


class InputPanel(BoxLayout):
    def __init__(self, on_calculate, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = 16
        self.size_hint = (0.49, None)
        self.bind(minimum_height=self.setter("height"))
        self.on_calculate = on_calculate
        self.fields = {}
        self.selects = {}

        panel = Panel("ВХОДНЫЕ ДАННЫЕ")
        panel.add_widget(self.section_cable_span())
        panel.add_widget(self.section_optical_module())
        panel.add_widget(self.section_environment())
        panel.add_widget(self.section_documentation())
        panel.add_widget(self.action_row())
        self.add_widget(panel)

    def add_field(self, label, key, default):
        field = FieldBox(label, HighlightedTextInput(text=str(default)))
        self.fields[key] = field.input
        return field

    def add_select(self, label, key, default, count):
        button = CustomButton(text=str(default))
        dropdown = CustomDropDown(count)
        button.bind(on_release=dropdown.open)
        dropdown.bind(on_select=lambda _, value: setattr(button, "text", value))
        self.selects[key] = button
        return FieldBox(label, button)

    def section_cable_span(self):
        box = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        box.bind(minimum_height=box.setter("height"))
        box.add_widget(SectionTitle(text="Кабель и пролет"))
        grid = make_grid(cols=2)
        for label, key, default in (
            ("Масса кабеля, кг/км", "weight", 100),
            ("Внешний диаметр, мм", "diameter", 10),
            ("Высота подвеса, м", "height", 20),
            ("Расстояние между опорами, м", "length", 100),
        ):
            grid.add_widget(self.add_field(label, key, default))
        box.add_widget(grid)
        return box

    def section_optical_module(self):
        box = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        box.bind(minimum_height=box.setter("height"))
        box.add_widget(SectionTitle(text="Оптический модуль"))
        grid = make_grid(cols=2)
        for label, key, default in (
            ("Радиус скрутки R", "radius_sqr", 2),
            ("Шаг скрутки S", "step_sqr", 4),
            ("Зазор волокна, мм", "r_delta", 0.1),
            ("Избыточная длина волокна", "e_izb", 0.01),
            ("Допустимое удлинение ОВ", "e_ov", 0.02),
            ("Диаметр по скрутке, мм", "d_scr", 8),
            ("Промежуточная оболочка, мм", "h_int", 1),
            ("Наружная оболочка, мм", "h_out", 1),
            ("Слой силовых нитей, мм", "h_th", 1),
            ("Остаточное удлинение", "e_ost", 0.005),
        ):
            grid.add_widget(self.add_field(label, key, default))
        box.add_widget(grid)
        return box

    def section_environment(self):
        box = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        box.bind(minimum_height=box.setter("height"))
        box.add_widget(SectionTitle(text="Климатические районы"))
        grid = make_grid(cols=3)
        grid.add_widget(self.add_select("Район по ветру", "area_wind", 2, 7))
        grid.add_widget(self.add_select("Район по гололеду", "area_ice", 2, 7))
        grid.add_widget(self.add_select("Тип местности", "type_area", 1, 3))
        box.add_widget(grid)
        return box

    def section_documentation(self):
        panel = Panel("ПО ДОКУМЕНТАЦИИ")
        panel.padding = [14, 10, 14, 14]
        panel.add_widget(
            BodyText(
                text=(
                    "Реализованы базовые разделы: 1.2-1.3, 1.6, 2.1-2.8. "
                    "PDF также описывает расширение модели: максимальная нагрузка Wmax, "
                    "кубическое уравнение для Smax, монтажная таблица, температурные режимы "
                    "и проверки допустимости 2.9-2.19."
                )
            )
        )
        return panel

    def action_row(self):
        row = BoxLayout(orientation="horizontal", spacing=12, size_hint_y=None, height=54)
        row.add_widget(PrimaryButton(text="РАССЧИТАТЬ", on_press=lambda *_: self.on_calculate()))
        row.add_widget(
            CustomBottonSerialization(
                text="Сохранить",
                width=140,
                on_release=lambda *_: ser.open_save_popup(self.collect_data()),
            )
        )
        row.add_widget(
            CustomBottonSerialization(
                text="Открыть",
                width=120,
                on_release=lambda *_: ser.open_load_popup(self.load_and_draw),
            )
        )
        status = Label(
            text="Готово к расчету",
            color=COLORS["success"],
            font_size="14sp",
            halign="left",
            valign="middle",
        )
        status.bind(size=lambda instance, *_: setattr(instance, "text_size", (instance.width, None)))
        row.add_widget(status)
        return row

    def values(self):
        values = [
            float(self.fields["weight"].text),
            float(self.fields["diameter"].text),
            float(self.fields["height"].text),
            float(self.fields["radius_sqr"].text),
            float(self.fields["step_sqr"].text),
            float(self.fields["r_delta"].text),
            float(self.fields["e_izb"].text),
            float(self.fields["e_ov"].text),
            float(self.fields["d_scr"].text),
            float(self.fields["h_int"].text),
            float(self.fields["h_out"].text),
            float(self.fields["h_th"].text),
            float(self.fields["e_ost"].text),
            float(self.fields["length"].text),
            int(float(self.selects["area_wind"].text)),
            int(float(self.selects["area_ice"].text)),
            int(float(self.selects["type_area"].text)),
        ]
        return values

    def collect_data(self):
        data = {key: widget.text for key, widget in self.fields.items()}
        data.update({key: widget.text for key, widget in self.selects.items()})
        return data

    def load_and_draw(self, data):
        for key, value in data.items():
            if key in self.fields:
                self.fields[key].text = str(value)
            if key in self.selects:
                self.selects[key].text = str(value)


class ResultsPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = 16
        self.size_hint = (0.51, None)
        self.bind(minimum_height=self.setter("height"))
        self.metric_cards = {}
        self.graph_anchor = None
        self.graph = None

        self.results = Panel("РЕЗУЛЬТАТЫ РАСЧЕТА")
        self.metric_grid = GridLayout(cols=3, spacing=14, size_hint_y=None)
        self.metric_grid.bind(minimum_height=self.metric_grid.setter("height"))
        for key, title, unit in (
            ("Ecab", "Модуль/жесткость модели", "условная величина"),
            ("Scab", "Сечение кабеля", "мм2"),
            ("MDRN", "МДРН", "Н"),
            ("e_dop", "Допустимое удлинение", "доля"),
            ("S", "Стрела провиса", "м"),
            ("L_cab", "Длина подвешенного кабеля", "м"),
            ("Weight_ice", "Вес при гололеде", "Н/м"),
            ("Weight_wind", "Ветровая нагрузка", "Н/м"),
            ("Dcab", "Наружный диаметр", "мм"),
        ):
            card = MetricCard(title, unit=unit)
            self.metric_cards[key] = card
            self.metric_grid.add_widget(card)
        self.results.add_widget(self.metric_grid)
        self.add_widget(self.results)

        self.chart_panel = Panel("СХЕМА ПОДВЕСА")
        self.graph_anchor = AnchorLayout(size_hint_y=None, height=410, anchor_x="center", anchor_y="center")
        apply_rect_background(self.graph_anchor, COLORS["surface_muted"], COLORS["border"])
        self.chart_panel.add_widget(self.graph_anchor)
        self.add_widget(self.chart_panel)

        self.notes = Panel("АНАЛИТИЧЕСКИЕ ЗАМЕЧАНИЯ")
        self.notes_label = BodyText(text="Выполните расчет, чтобы увидеть сводку по нагрузкам и допущениям модели.")
        self.notes.add_widget(self.notes_label)
        self.add_widget(self.notes)

    def render(self, cable):
        values = {
            "Ecab": fmt(cable.Ecab, 3),
            "Scab": fmt(cable.Scab, 3),
            "MDRN": fmt(cable.MDRN, 3),
            "e_dop": fmt(cable.e_dop, 5),
            "S": fmt(cable.S, 3),
            "L_cab": fmt(cable.L_cab, 3),
            "Weight_ice": fmt(cable.Weight_ice, 3),
            "Weight_wind": fmt(cable.Weight_wind, 3),
            "Dcab": fmt(cable.Dcab, 3),
        }
        for key, value in values.items():
            self.metric_cards[key].set_value(value)

        self.graph_anchor.clear_widgets()
        buf = plotting.generate_span_scheme(cable)
        core_image = CoreImage(buf, ext="png")
        self.graph = Image(texture=core_image.texture, fit_mode="contain", size_hint=(1, 1))
        self.graph_anchor.add_widget(self.graph)

        self.notes_label.text = (
            f"Гололедный район {int(cable.area_ice)} дает толщину стенки C = {fmt(cable.C, 1)} мм. "
            f"Ветровой район {int(cable.area_wind)} и тип местности {int(cable.type_area)} "
            f"дают расчетную ветровую нагрузку {fmt(cable.Weight_wind, 3)} Н/м. "
            "Следующий этап по PDF: добавить Wmax, Smax и проверки допустимости по разделам 2.9-2.19."
        )
