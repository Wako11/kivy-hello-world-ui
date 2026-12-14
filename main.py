from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class GreetingApp(App):
    def build(self):
        # 1. Create a vertical layout to stack widgets

        layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        # 2. Create a Label to display messages
        self.greeting_label = Label(
            text="What is your name?",
            font_size=24
        )
        layout.add_widget(self.greeting_label)

        # 3. Create a single-line TextInput for user typing
        self.name_input = TextInput(
            hint_text="Enter your name here",
            multiline=False,
            size_hint_y=None,
            height=45
        )
        layout.add_widget(self.name_input)

        # 4. Create a button and bind it to a function
        greet_button = Button(
            text='Say Hello',
            size_hint_y=None,
            height=50
        )
        greet_button.bind(on_press=self.on_button_press)
        layout.add_widget(greet_button)

        # 5. Return the root layout widget
        return layout


    def on_button_press(self, instance):
        # Read text from the input box and update label
        user_name = self.name_input.text.strip()
        if user_name:
            self.greeting_label.text = f"Hello, {user_name}!"
        else:
            self.greeting_label.text = "Please type a name first."


if __name__ == "__main__":
    GreetingApp().run()