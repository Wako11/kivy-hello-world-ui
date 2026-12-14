from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class TodoApp(App):
    def build(self):
        # Main vetical container
        root = BoxLayout(orientation="vertical", padding=20, spacing=15)

        # App Header

        header = Label(
            text="Kivy Task Manager",
            font_size = 26,
            bold=True,
            size_hint_y=None,
            height=45
        )
        root.add_widget(header)

        # Input row (Horizontal BoxLayout)
        input_row = BoxLayout(orientation="horizontal", spacing=10, size_hint_y=None, height=45)

        self.task_input = TextInput(
            hint_text ="Add a new task...",
            multiline=False
        )
        self.task_input.bind(on_text_validate=self.add_task) # Allow pressing Enter

        add_btn = Button(
            text="Add",
            size_hint_x = None,
            width=90,
            background_color=(0.2, 0.6, 0.86, 1)
        )
        add_btn.bind(on_press=self.add_task)

        input_row.add_widget(self.task_input)
        input_row.add_widget(add_btn)
        root.add_widget(input_row)

        # Scrollable container for tasks
        scroll = ScrollView()
        self.task_list = BoxLayout(
            orientation="vertical",
            spacing=8,
            size_hint_y=None
        )
        #Ensure the task list grows dyanamically so ScrollView knows when to scroll
        self.task_list.bind(minimum_height=self.task_list.setter("height"))

        scroll.add_widget(self.task_list)
        root.add_widget(scroll)

        return root

    def add_task(self, instance):
        task_text = self.task_input.text.strip()
        if not task_text:
            return
        # Create a horizontal row for new task
        task_row = BoxLayout(orientation="horizontal", size_hint_y=None, height=40, spacing=10)

        task_label = Label(
            text=task_text,
            halign="left",
            valign="middle"
        )
        task_label.bind(size=task_label.setter("text_size"))

        delete_btn = Button(
            text="Done",
            size_hint_x=None,
            width=75,
            background_color=(0.85, 0.3, 0.3, 1)
        )
        # Pass the specific row to the delete method
        delete_btn.bind(on_press= lambda btn: self.remove_task(task_row))

        task_row.add_widget(task_label)
        task_row.add_widget(delete_btn)
        self.task_list.add_widget(task_row)

        # Clear the input box

        self.task_input.text= ""

    def remove_task(self, task_row):
        self.task_list.remove_widget(task_row)


if __name__=="__main__":
    TodoApp().run()