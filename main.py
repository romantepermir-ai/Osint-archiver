from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
import requests
from bs4 import BeautifulSoup

class DisclaimerPopup(Popup):
    def __init__(self, on_accept, **kwargs):
        super().__init__(**kwargs)
        self.title = "⚠️ ВАЖНОЕ ПРЕДУПРЕЖДЕНИЕ"
        self.size_hint = (0.9, 0.6)
        content = BoxLayout(orientation='vertical', padding=10)
        content.add_widget(Label(
            text="ТОЛЬКО ДЛЯ МОНИТОРИНГА СВОИХ ПУБЛИЧНЫХ ПРОФИЛЕЙ!\n\nЗапрещено отслеживать других людей без их согласия.\n\nНажимая 'Принимаю', вы берёте ответственность на себя.",
            halign='center'
        ))
        btn = Button(text="ПРИНИМАЮ", size_hint_y=0.3)
        btn.bind(on_release=lambda x: (self.dismiss(), on_accept()))
        content.add_widget(btn)
        self.content = content

class OSINTApp(App):
    def build(self):
        popup = DisclaimerPopup(on_accept=lambda: None)
        popup.open()
        
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        self.url_input = TextInput(hint_text='https://vk.com/your_profile')
        self.btn = Button(text='ПРОВЕРИТЬ', on_press=self.check_profile)
        self.result = Label(text='Результаты появятся здесь')
        
        layout.add_widget(Label(text='OSINT ARCHIVER'))
        layout.add_widget(self.url_input)
        layout.add_widget(self.btn)
        layout.add_widget(self.result)
        
        return layout
    
    def check_profile(self, instance):
        url = self.url_input.text
        if not url:
            self.result.text = 'Введите URL'
            return
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            title = soup.title.string if soup.title else 'Не найдено'
            self.result.text = f'Доступен: {title[:100]}'
        except Exception as e:
            self.result.text = f'Ошибка: {str(e)[:100]}'

if __name__ == '__main__':
    OSINTApp().run()
