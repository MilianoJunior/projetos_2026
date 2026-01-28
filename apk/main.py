from kivy.app import App
from kivy.uix.label import Label # pip install kivy
from kivy.uix.button import Button  # pip install kivy

class MyApp(App):
    def build(self):
        btn = Button(text="Click Me!")
        btn.bind(on_press=self.on_button_press)
        return btn
        return Label(text="Hello, Android!")

if __name__ == "__main__":
    MyApp().run()