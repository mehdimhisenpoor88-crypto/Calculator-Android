
import kivy
kivy.require("2.0.0")

import math
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

Window.clearcolor = (0.08, 0.08, 0.08, 1)

class Calculator(App):

    def build(self):
        self.title = "ماشین حساب حرفه‌ای"

        root = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=10
        )

        self.display = TextInput(
            text="",
            font_size=32,
            readonly=True,
            halign="right",
            multiline=False,
            size_hint_y=0.22,
            background_color=(0.15, 0.15, 0.15, 1),
            foreground_color=(1, 1, 1, 1)
        )

        root.add_widget(self.display)

        buttons = [
            ["C", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["(", "0", ")", "^"],
            ["√", ".", "π", "="],
            ["sin", "cos", "tan", "log"],
            ["e", "(", ")", " "]
        ]

        grid = GridLayout(
            cols=4,
            spacing=5
        )

        for row in buttons:
            for value in row:

                color = (
                    (1, 0.55, 0, 1)
                    if value in ["÷", "×", "-", "+", "="]
                    else (0.2, 0.2, 0.2, 1)
                )

                btn = Button(
                    text=value,
                    font_size=22,
                    bold=True,
                    background_normal="",
                    background_color=color
                )

                btn.bind(
                    on_release=lambda instance, v=value: self.click(v)
                )

                grid.add_widget(btn)

        root.add_widget(grid)

        return root

    def click(self, value):

        if value == " ":
            return

        if value == "C":
            self.display.text = ""

        elif value == "⌫":
            self.display.text = self.display.text[:-1]

        elif value == "=":
            self.calculate()

        elif value == "√":
            self.display.text += "sqrt("

        elif value == "π":
            self.display.text += "pi"

        elif value == "%":
            self.display.text += "/100"

        else:
            self.display.text += value

    def calculate(self):

        try:
            expr = self.display.text

            expr = expr.replace("×", "*")
            expr = expr.replace("÷", "/")
            expr = expr.replace("^", "**")

            allowed = {
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log10,
                "pi": math.pi,
                "e": math.e
            }

            result = eval(
                expr,
                {"__builtins__": {}},
                allowed
            )

            self.display.text = str(result)

        except Exception:
            self.display.text = "خطا"


if __name__ == "__main__":
    Calculator().run()
