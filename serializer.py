from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.button import Button
import json

# ===== СОХРАНЕНИЕ =====
class SaveDialog(BoxLayout):
    def __init__(self, data_dict, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.data = data_dict
        self.filechooser = FileChooserIconView()
        self.add_widget(self.filechooser)

        self.save_btn = Button(text="Сохранить", size_hint_y=None, height=40)
        self.save_btn.bind(on_release=self.save_json)
        self.add_widget(self.save_btn)

    def save_json(self, *_):
        path = self.filechooser.path + "/project.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)
        self.parent_popup.dismiss()

# ===== ЗАГРУЗКА =====
class LoadDialog(BoxLayout):
    def __init__(self, load_callback, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.callback = load_callback
        self.filechooser = FileChooserIconView(filters=["*.json"])
        self.add_widget(self.filechooser)

        self.load_btn = Button(text="Загрузить", size_hint_y=None, height=40)
        self.load_btn.bind(on_release=self.load_json)
        self.add_widget(self.load_btn)

    def load_json(self, *_):
        selected = self.filechooser.selection
        if selected:
            with open(selected[0], "r", encoding="utf-8") as f:
                data = json.load(f)
            self.callback(data)
        self.parent_popup.dismiss()

# ===== ФУНКЦИИ ВЫЗОВА ПОПАПОВ =====
def open_save_popup(data_dict):
    content = SaveDialog(data_dict)
    popup = Popup(title="Сохранить проект", content=content, size_hint=(0.9, 0.9))
    content.parent_popup = popup
    popup.open()

def open_load_popup(on_loaded_callback):
    content = LoadDialog(load_callback=on_loaded_callback)
    popup = Popup(title="Загрузить проект", content=content, size_hint=(0.9, 0.9))
    content.parent_popup = popup
    popup.open()
