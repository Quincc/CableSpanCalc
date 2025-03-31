import random
import math
from math import pi as PI


class Cable:
    def __init__(self, weight, diametr, height, radius_sqr, step_sqr, r_delta, e_izb, e_ov, d_scr, h_int, h_out, h_th,
                 e_ost, length, area_wind, area_ice, type_area):
        self.weight = weight  # Масса кабеля
        self.diameter = diametr  # Диаметр
        self.height = height  # Высота подвеса кабеля
        self.radius_sqr = radius_sqr  # Радиус скрутки
        self.step_sqr = step_sqr  # Шаг скрутки
        self.r_delta = r_delta  # Зазор между оптическим волокном и внутренней стенкой модуля
        self.Ecab = 0.0  # Модуль упругости кабеля
        self.Scab = 0.0  # Сечение кабеля
        self.e_izv = e_izb  # Избыточная длина волокна в модуле
        self.e_v = e_ov  # Максимально допустимое удлинение оптического волокна
        self.e_k = 0.0  # Допустимое удлинение кабеля, при котором волокно не подвергается механическому напряжению
        self.e_dop = 0.0  # Максимально допустимое удлинение кабеля
        self.MDRN = 0.0  # Максимально допустимую растягивающую нагрузку на кабель (МДРН)
        self.Dcab = 0.0  # Наружный диаметр кабеля
        self.Dscr = d_scr  # Диаметр по скрутке
        self.h_int_shel = h_int  # Толщина промежуточной оболочки (при ее наличии)
        self.h_out_shel = h_out  # Толщина наружной оболочки
        self.h_threads = h_th  # Толщина слоя силовых нитей
        self.e_ost = e_ost  # Остаточное удлинение кабеля
        self.E_end = 0.0  # Конечный модуль упругости
        self.E_ext = 0.0  # Модуль упругости после вытяжки
        self.e_ext = 0.0  # Удлинение СОК после 25 летней вытяжки
        self.R_bend = 0.0  # Минимально допустимый радиус изгиба кабеля
        self.Weight = 0.0  # Вас кабеля,
        self.H = 1000  # Растягивающая нагрузка, Н/м
        self.L = length  # Расстояние между опорами, м
        self.S = 0.0  # Стрела провеса, м
        self.L1 = 0.0  # Малый эквивалентный пролет, м
        self.L2 = 0.0  # Большой эквивалентный пролет, м
        self.S1 = 0.0  # Стрела провиса S1, м
        self.S2 = 0.0  # Стрела провиса S2, м
        self.h = 0.0  # Перепад высот между точками подвеса кабеля, м
        self.L_cab = 0.0  # Длина подвешенного кабеля
        self.L_cab_unload = 0.0  # Длина ненагруженного кабеля
        self.area_wind = area_wind  # Зона ветра
        self.area_ice = area_ice  # Зона гололеда
        self.type_area = type_area  # Тип местности
        self.Weight_ice = 0.0  # Вес при ветре и гололеде
        self.Ki = 1.5  # Коэффициент, учитывающий изменение толщины стенки гололеда по высоте
        self.Kd = 0.8  # Коэффициент, учитывающий изменение толщины стенки гололеда по диаметру провода
        self.C = 0.0  # Толщина стенки гололеда, мм
        self.Weight_wind = 0.0  # Ветровая нагрузка, Н/м

    def calc_method(self):
        self.cal_initial_modulu_elasticity()
        self.calc_cable_cross_section()
        self.calc_max_permissible_tensile_load()
        # self.calc_cable_weight()
        # self.calc_outer_diameter_cable()
        # self.calc_final_modul_elasticity()
        # self.modulus_elasticity_extraction()
        # self.min_allow_bending_radius_cable()
        self.cable_weight()
        # self.tensile_load_acting_cable()
        self.height_difference_supports()
        self.length_suspended_cable()
        # self.length_cable_unloaded_state()
        self.weight_max_ice()
        self.weight_wind_ice()

    def cal_initial_modulu_elasticity(self):  # Начальный модуль упругости
        self.Ecab = PI * self.diameter**2 / 4

    def calc_cable_cross_section(self):  # Сечение кабеля
        self.Scab = PI * self.diameter**2 / 4

    def calc_max_permissible_tensile_load(self):  # Расчет максимально допустимой растягивающей нагрузки
        try:
            self.e_k = -1 + math.sqrt(1 + (4 * PI ** 2 * self.radius_sqr ** 2 / self.step_sqr ** 2) *
                                      (2 * self.r_delta / self.radius_sqr - self.r_delta**2/self.radius_sqr**2))
            self.e_dop = self.e_k + self.e_izv + self.e_v
            self.MDRN = self.Ecab * self.Scab * self.e_dop
        except:
            print('Failed')

    def calc_cable_weight(self):  # Масса кабеля
        self.weight = 0.0

    def calc_outer_diameter_cable(self):  # Наружный диаметр кабеля
        self.Dcab = self.Dscr + 2 * self.h_threads + 2 * self.h_int_shel + 2 * self.h_out_shel

    def calc_final_modul_elasticity(self):  # Конечный модуль упругости
        self.E_end = self.MDRN / (self.e_dop - self.e_ost) * self.Scab

    def modulus_elasticity_extraction(self):  # Модуль упругости после вытяжки
        self.E_ext = self.MDRN * 0.5 * (self.e_dop/(0.5*self.e_dop + self.e_ext)) / (self.e_dop * self.Scab)

    def min_allow_bending_radius_cable(self):  # Минимально допустимый радиус изгиба кабеля
        self.R_bend = 20 * self.Dcab

    def cable_weight(self):  # Вес кабеля
        self.Weight = self.weight * 9.81 / 1000

    def tensile_load_acting_cable(self):  # Растягивающая нагрузка, действующая на кабель
        self.H = self.Weight * self.L**2 / (8 * self.S)

    def height_difference_supports(self):  # Перепад высот между опорами
        # self.L1 = self.L - (2 * self.h * self.H) / (self.Weight * self.L)
        # self.L2 = self.L + (2 * self.h * self.H) / (self.Weight * self.L)
        # self.S1 = self.Weight * self.L1**2 / (8 * self.H)
        # self.S2 = self.Weight * self.L2**2 / (8 * self.H)
        self.S = self.Weight * self.L**2 / (8 * self.H)
        self.S1 = self.S2 = self.S
        self.L1 = self.L2 = self.L

    def length_suspended_cable(self):  # Длина подвешенного кабеля
        self.L_cab = self.L + (4/3) * (self.S1**2 / self.L1 + self.S2**2 / self.L2)

    def length_cable_unloaded_state(self):  # Длина кабеля в ненагруженном состоянии:
        self.L_cab_unload = self.L_cab / (1 + self.H/self.Ecab*self.Scab)

    def weight_max_ice(self):  # Вес кабеля при воздействии максимального гололеда.
        p = 0.9 * math.pow(10, -3)
        self.Ki = 1.5
        self.Kd = 0.8
        self.C = 10 + (self.area_ice - 1) * 5
        self.Weight_ice = self.Weight + p * 9.81 * PI * self.Ki * self.Kd * self.C * (self.diameter + self.C)

    def weight_wind_ice(self):  # Ветровая нагрузка на кабель при гололеде
        w0 = 0
        kw = 0
        if self.area_wind == 1: w0 = 400
        elif self.area_wind == 2: w0 = 500
        elif self.area_wind == 3: w0 = 650
        elif self.area_wind == 4: w0 = 800
        elif self.area_wind == 5: w0 = 1000
        elif self.area_wind == 6: w0 = 1250
        elif self.area_wind == 7: w0 = 1500
        kl = random.uniform(1, 1.2)
        a = random.uniform(0.7, 1)
        if self.type_area == 1:
            kw = 1 + self.height / 50 * 0.25
        elif self.type_area == 2:
            kw = 0.65 + self.height / 50 * 0.25
        elif self.type_area == 3:
            kw = 0.4 + self.height / 50 * 0.25
        cx = 1.1
        self.Weight_wind = a * kl * kw * cx * w0 * (self.Dcab + 2*self.Ki*self.Kd*self.C) * 0.001


