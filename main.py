
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

class MyAndroidApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        title = Label(
            text="My First Android App",
            font_size=25
        )

        button = Button(
            text="Click Me",
            font_size=22
        )

        button.bind(on_press=self.on_click)

        layout.add_widget(title)
        layout.add_widget(button)

        return layout

    def on_click(self, instance):
        instance.text = "Welcome Machi!"

MyAndroidApp().run()
