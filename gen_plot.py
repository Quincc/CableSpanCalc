# Повторно импортируем всё после сброса окружения
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO

# Генерация изображения профиля пролета ЛЭП
def generate_span_plot(span_length, pole_height, sag):
    terrain_heights = [10, 8, 6, 5, 6, 7, 9]  # упрощённый рельеф

    x = np.linspace(0, span_length, len(terrain_heights))
    terrain = np.array(terrain_heights)

    # Парабола провода
    wire_x = np.linspace(00, span_length)
    wire_y = ((wire_x - span_length/2)**2) * (4 * sag / span_length**2) + (pole_height - sag)

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(x, terrain, label="Relief", color="black")
    ax.plot(wire_x, wire_y, label="Wire", color="magenta")

    # Опоры
    ax.vlines([0, span_length], ymin=0, ymax=pole_height, colors="blue", label="Supports")

    # Настройки графика
    ax.set_title("Power line span profile")
    ax.set_xlabel("Length, м")
    ax.set_ylabel("Height, м")
    ax.legend()
    ax.grid(True)
    ax.set_xlim(-50, span_length + 20)
    ax.set_ylim(0, pole_height + 2)

    # Сохраняем в буфер
    buf = BytesIO()
    plt.savefig(buf, format='png')
    plt.close(fig)
    buf.seek(0)

    return buf

# Сохраняем изображение в файл для Kivy
#with open("/Users/maximgolovchenko/Documents/University/Bonch/Диплом/CableSpanCalc/span_plot.png", "wb") as f:
 #   f.write(generate_span_plot().read())