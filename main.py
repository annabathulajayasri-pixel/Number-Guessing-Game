
import random

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class NumberGuessingApp(App):

    def build(self):

        # Dark purple background
        Window.clearcolor = (0.07, 0.04, 0.18, 1)

        # Main layout
        self.layout = BoxLayout(
            orientation="vertical",
            padding=[dp(25), dp(30), dp(25), dp(30)],
            spacing=dp(20)
        )

        # Game title
        self.title_label = Label(
            text="[color=BB75FF]NUMBER[/color]\n"
                 "[color=00DDFF]GUESSING GAME[/color]",
            markup=True,
            font_size=sp(34),
            bold=True,
            halign="center",
            valign="middle",
            size_hint_y=0.25
        )

        self.title_label.bind(
            size=self.update_label
        )

        # Welcome message
        self.message = Label(
            text="WELCOME, PLAYER!\n\n"
                 "Guess a number between 1 and 100.",
            font_size=sp(23),
            color=(1, 1, 1, 1),
            halign="center",
            valign="middle",
            size_hint_y=0.30
        )

        self.message.bind(
            size=self.update_label
        )

        # Start button
        self.start_button = Button(
            text="START GAME",
            font_size=sp(25),
            bold=True,
            color=(1, 1, 1, 1),
            background_normal="",
            background_down="",
            background_color=(0.48, 0.17, 0.88, 1),
            size_hint_y=0.18
        )

        self.start_button.bind(
            on_press=self.start_game
        )

        self.layout.add_widget(self.title_label)
        self.layout.add_widget(self.message)
        self.layout.add_widget(self.start_button)

        return self.layout

    # Adjust text to fit screen
    def update_label(self, instance, value):
        instance.text_size = (
            instance.width - dp(20),
            None
        )

    # Create a colourful button
    def create_button(self, text, color):

        return Button(
            text=text,
            font_size=sp(24),
            bold=True,
            color=(1, 1, 1, 1),
            background_normal="",
            background_down="",
            background_color=color,
            size_hint_y=None,
            height=dp(70)
        )

    # Start game
    def start_game(self, instance):

        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        self.layout.clear_widgets()

        self.message.text = (
            "GUESS THE SECRET NUMBER!\n"
            "Choose between 1 and 100."
        )

        self.message.color = (1, 1, 1, 1)

        # Number input
        self.guess_input = TextInput(
            hint_text="Enter your guess",
            multiline=False,
            input_filter="int",
            font_size=sp(25),
            halign="center",
            foreground_color=(0, 0.9, 1, 1),
            hint_text_color=(0.65, 0.65, 0.75, 1),
            cursor_color=(0, 0.9, 1, 1),
            background_normal="",
            background_active="",
            background_color=(0.16, 0.12, 0.30, 1),
            size_hint_y=None,
            height=dp(70)
        )

        # Guess button
        self.guess_button = self.create_button(
            "GUESS",
            (0.02, 0.60, 0.85, 1)
        )

        self.guess_button.bind(
            on_press=self.check_guess
        )

        self.guess_input.bind(
            on_text_validate=self.check_guess
        )

        # Attempt counter
        self.attempt_label = Label(
            text="ATTEMPTS: 0",
            font_size=sp(20),
            bold=True,
            color=(1, 0.83, 0.25, 1),
            size_hint_y=None,
            height=dp(50)
        )

        self.layout.add_widget(self.title_label)
        self.layout.add_widget(self.message)
        self.layout.add_widget(self.guess_input)
        self.layout.add_widget(self.guess_button)
        self.layout.add_widget(self.attempt_label)

    # Check guess
    def check_guess(self, instance):

        try:
            guess = int(self.guess_input.text)

        except ValueError:

            self.message.text = "PLEASE ENTER A NUMBER!"
            self.message.color = (1, 0.3, 0.5, 1)
            return

        if guess < 1 or guess > 100:

            self.message.text = (
                "INVALID NUMBER!\n"
                "Enter between 1 and 100."
            )

            self.message.color = (1, 0.3, 0.5, 1)
            return

        self.attempts += 1

        self.attempt_label.text = (
            f"ATTEMPTS: {self.attempts}"
        )

        if guess < self.secret_number:

            self.message.text = (
                "TOO LOW!\n"
                "Try a bigger number."
            )

            self.message.color = (0, 0.85, 1, 1)

        elif guess > self.secret_number:

            self.message.text = (
                "TOO HIGH!\n"
                "Try a smaller number."
            )

            self.message.color = (1, 0.35, 0.75, 1)

        else:

            self.show_winner()
            return

        self.guess_input.text = ""
        self.guess_input.focus = True

    # Winning screen
    def show_winner(self):

        self.message.text = (
            "CONGRATULATIONS!\n\n"
            "YOU WON! 🎉\n\n"
            f"Total attempts: {self.attempts}"
        )

        self.message.color = (0.25, 1, 0.55, 1)

        self.guess_input.disabled = True
        self.guess_button.disabled = True

        self.play_again_button = self.create_button(
            "PLAY AGAIN",
            (0.08, 0.72, 0.38, 1)
        )

        self.play_again_button.bind(
            on_press=self.start_game
        )

        self.layout.add_widget(
            self.play_again_button
        )


if __name__ == "__main__":
    NumberGuessingApp().run()
