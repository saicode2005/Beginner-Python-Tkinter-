import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class CricketGame(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.score = 0
        self.game_over = False

        self.status_label = Label(text="Press BAT to play!", font_size=24)
        self.score_label = Label(text="Score: 0", font_size=24)

        self.bat_button = Button(text="BAT", font_size=24, size_hint=(1, 0.3))
        self.bat_button.bind(on_press=self.bat)

        self.reset_button = Button(text="RESET", font_size=24, size_hint=(1, 0.3))
        self.reset_button.bind(on_press=self.reset_game)

        self.add_widget(self.status_label)
        self.add_widget(self.score_label)
        self.add_widget(self.bat_button)
        self.add_widget(self.reset_button)

    def bat(self, instance):
        if self.game_over:
            return

        player_run = random.randint(0, 6)
        computer_run = random.randint(0, 6)

        if player_run == computer_run:
            self.status_label.text = f"OUT! You scored {self.score} runs 😢"
            self.game_over = True
        else:
            self.score += player_run
            self.status_label.text = f"You scored {player_run} runs!"
            self.score_label.text = f"Score: {self.score}"

    def reset_game(self, instance):
        self.score = 0
        self.game_over = False
        self.status_label.text = "Press BAT to play!"
        self.score_label.text = "Score: 0"

class CricketApp(App):
    def build(self):
        return CricketGame()

if __name__ == "__main__":
    CricketApp().run()