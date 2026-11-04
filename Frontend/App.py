"""Tkinter desktop interface for the expression calculator."""

import tkinter as tk
from tkinter import ttk

from Backend.Calculator import calculate


class CalculatorApp:
    """Build and run the calculator window."""

    BUTTON_ROWS = (
        (("sin", "sin("), ("cos", "cos("), ("tan", "tan("),
         ("asin", "asin("), ("acos", "acos("), ("atan", "atan(")),
        (("√", "sqrt("), ("∛", "cbrt("), ("root", "root("),
         (",", ","), ("(", "("), (")", ")")),
        (("7", "7"), ("8", "8"), ("9", "9"), ("//", "//"), ("%", "%"), ("!", "!")),
        (("4", "4"), ("5", "5"), ("6", "6"), ("×", "*"), ("÷", "/"), ("xʸ", "**")),
        (("1", "1"), ("2", "2"), ("3", "3"), ("+", "+"), ("−", "-"), ("(", "(")),
        (("0", "0"), (".", "."), ("AC", "CLEAR"), ("factorial", "factorial("),
         ("⌫", "BACKSPACE"), ("=", "EQUALS")),
    )

    def __init__(self, window: tk.Tk | None = None):
        self.window = window or tk.Tk()
        self.window.title("Calculator")
        self.window.minsize(440, 520)
        self.window.configure(background="#171923")

        self.expression = tk.StringVar()
        self.result_text = tk.StringVar(value="Enter an expression (DEG)")
        self._build_interface()

        self.window.bind("<Return>", lambda _event: self.evaluate())
        self.window.bind("<Escape>", lambda _event: self.clear())
        self.window.bind("<Control-BackSpace>", lambda _event: self.clear())

    def _build_interface(self) -> None:
        style = ttk.Style(self.window)
        style.configure(
            "Calculator.TEntry",
            fieldbackground="#222633",
            foreground="#000000",
            insertcolor="#000000",
            padding=14,
            font=("Segoe UI", 22),
        )

        container = tk.Frame(self.window, bg="#171923", padx=18, pady=18)
        container.pack(fill="both", expand=True)

        self.expression_entry = ttk.Entry(
            container,
            textvariable=self.expression,
            style="Calculator.TEntry",
            justify="right",
        )
        self.expression_entry.pack(fill="x", pady=(0, 8), ipady=8)
        self.expression_entry.focus_set()

        result = tk.Label(
            container,
            textvariable=self.result_text,
            bg="#171923",
            fg="#9ca6b8",
            anchor="e",
            font=("Segoe UI", 12),
            height=2,
        )
        result.pack(fill="x", pady=(0, 12))

        buttons = tk.Frame(container, bg="#171923")
        buttons.pack(fill="both", expand=True)
        for column in range(6):
            buttons.columnconfigure(column, weight=1, uniform="calculator-buttons")
        for row in range(len(self.BUTTON_ROWS)):
            buttons.rowconfigure(row, weight=1, uniform="calculator-buttons")

        for row_index, row in enumerate(self.BUTTON_ROWS):
            for column_index, (label, value) in enumerate(row):
                button = tk.Button(
                    buttons,
                    text=label,
                    command=lambda item=value: self._handle_button(item),
                    bg=self._button_color(value),
                    fg="#f4f5f7",
                    activebackground="#596783",
                    activeforeground="#ffffff",
                    relief="flat",
                    bd=0,
                    font=("Segoe UI", 12 if len(label) > 3 else 15),
                    cursor="hand2",
                )
                button.grid(
                    row=row_index,
                    column=column_index,
                    sticky="nsew",
                    padx=4,
                    pady=4,
                )

    @staticmethod
    def _button_color(value: str) -> str:
        if value in ("EQUALS",):
            return "#4b7bec"
        if value in ("CLEAR", "BACKSPACE"):
            return "#663f4e"
        if value in ("+", "-", "*", "/", "//", "%", "**", "!"):
            return "#30394b"
        if value.endswith("(") or value == ",":
            return "#262d3d"
        return "#222633"

    def _handle_button(self, value: str) -> None:
        if value == "CLEAR":
            self.clear()
        elif value == "BACKSPACE":
            self.backspace()
        elif value == "EQUALS":
            self.evaluate()
        else:
            self.insert(value)

    def insert(self, text: str) -> None:
        entry = self._get_entry()
        entry.insert(tk.INSERT, text)
        entry.focus_set()
        self.result_text.set("Enter an expression (DEG)")

    def clear(self) -> None:
        self.expression.set("")
        self.result_text.set("Enter an expression (DEG)")
        self._get_entry().focus_set()

    def backspace(self) -> None:
        entry = self._get_entry()
        selection = entry.selection_range()
        if selection:
            entry.delete(*selection)
        else:
            cursor = entry.index(tk.INSERT)
            if cursor > 0:
                entry.delete(cursor - 1)
        entry.focus_set()

    def evaluate(self) -> None:
        try:
            answer = calculate(self.expression.get())
        except (ValueError, ZeroDivisionError, OverflowError, TypeError) as error:
            self.result_text.set(f"Error: {error}")
            return
        self.result_text.set(f"= {answer}")

    def _get_entry(self) -> ttk.Entry:
        return self.expression_entry

    def run(self) -> None:
        self.window.mainloop()


def main() -> None:
    CalculatorApp().run()


if __name__ == "__main__":
    main()
