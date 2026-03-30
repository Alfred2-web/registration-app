import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class RegistrationApp(App):
    def build(self):
        self.title = "Registration Form"

        layout = BoxLayout(
            orientation='vertical',
            padding=30,
            spacing=10
        )

        # Header
        head_label = Label(
            text="User Registration App",
            font_size=26,
            bold=True,
            size_hint_y=None,
            height=40
        )

        # Inputs
        name_label = Label(text="Name", font_size=18)
        self.name_input = TextInput(multiline=False, font_size=18)

        email_label = Label(text="Email", font_size=18)
        self.email_input = TextInput(multiline=False, font_size=18)

        password_label = Label(text="Password", font_size=18)
        self.password_input = TextInput(multiline=False, password=True, font_size=18)

        confirm_label = Label(text="Confirm Password", font_size=18)
        self.confirm_input = TextInput(multiline=False, password=True, font_size=18)

        # Button
        submit_button = Button(
            text="Register",
            font_size=18,
            on_press=self.register
        )

        # Message label
        self.message_label = Label(text="", font_size=16)

        # Add widgets
        layout.add_widget(head_label)

        layout.add_widget(name_label)
        layout.add_widget(self.name_input)

        layout.add_widget(email_label)
        layout.add_widget(self.email_input)

        layout.add_widget(password_label)
        layout.add_widget(self.password_input)

        layout.add_widget(confirm_label)
        layout.add_widget(self.confirm_input)

        layout.add_widget(submit_button)
        layout.add_widget(self.message_label)

        return layout

    def register(self, instance):
        # collect data
        name = self.name_input.text
        email = self.email_input.text
        password = self.password_input.text
        confirm = self.confirm_input.text

        # validation
        if not all([name.strip(), email.strip(), password.strip(), confirm.strip()]):
            self.message_label.text = "Please fill all fields"
            return

        if password != confirm:
            self.message_label.text = "Passwords do not match"
            return

        # success
        self.message_label.text = "Registration successful!"


if __name__ == "__main__":
    RegistrationApp().run()