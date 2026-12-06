"""Desktop user interface for the calculator."""

import tkinter as tk
from tkinter import ttk

from Backend.brain import calculate, shunting_yard, tokenize


class CalculatorApp:
    BACKGROUND = "#111318"
    PANEL = "#1b1e25"
    KEY = "#292d36"
    KEY_HOVER = "#383e4a"
    TEXT = "#f4f5f7"
    MUTED = "#9ba3b4"
    ACCENT = "#7c8cff"
    EQUALS = "#596cf2"
    ERROR = "#ff7d85"

    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.configure(bg=self.BACKGROUND)
        self.root.minsize(340, 470)
        self.root.geometry("380x560")

        self.expression = tk.StringVar()
        self.status = tk.StringVar(value="Ready")
        self.formatting = False
        self._build_ui()
        self.expression.trace_add("write", self._format_expression)

        self.root.bind("<Return>", self._calculate_event)
        self.root.bind("<KP_Enter>", self._calculate_event)
        self.root.bind("<Escape>", lambda _event: self._clear())
        self.root.bind("<BackSpace>", lambda _event: self._delete())

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Calculator.TEntry",
            fieldbackground=self.PANEL,
            foreground=self.TEXT,
            insertcolor=self.TEXT,
            borderwidth=0,
            padding=(14, 18),
            font=("Segoe UI", 25),
        )

        outer = tk.Frame(self.root, bg=self.BACKGROUND, padx=18, pady=20)
        outer.pack(fill="both", expand=True)

        heading = tk.Frame(outer, bg=self.BACKGROUND)
        heading.pack(fill="x", pady=(0, 16))
        tk.Label(
            heading, text="CALCULATOR", bg=self.BACKGROUND,
            fg=self.MUTED, font=("Segoe UI", 10, "bold"),
        ).pack(side="left")
        tk.Label(
            heading, text="⌨  Enter to calculate", bg=self.BACKGROUND,
            fg=self.MUTED, font=("Segoe UI", 9),
        ).pack(side="right")

        self.display = ttk.Entry(
            outer, textvariable=self.expression, style="Calculator.TEntry", justify="right"
        )
        self.display.pack(fill="x", ipady=3)
        self.display.focus_set()

        self.status_label = tk.Label(
            outer, textvariable=self.status, anchor="e", bg=self.BACKGROUND,
            fg=self.MUTED, font=("Segoe UI", 10), height=2,
        )
        self.status_label.pack(fill="x", pady=(2, 10))

        keys = tk.Frame(outer, bg=self.BACKGROUND)
        keys.pack(fill="both", expand=True)
        for column in range(4):
            keys.columnconfigure(column, weight=1, uniform="key")
        for row in range(6):
            keys.rowconfigure(row, weight=1, uniform="key")

        layout = [
            [("AC", "clear"), ("DEL", "delete"), ("(", "("), (")", ")")],
            [("sin", "sin("), ("cos", "cos("), ("tan", "tan("), ("÷", "÷")],
            [("7", "7"), ("8", "8"), ("9", "9"), ("×", "x")],
            [("4", "4"), ("5", "5"), ("6", "6"), ("−", "-")],
            [("1", "1"), ("2", "2"), ("3", "3"), ("+", "+")],
            [("±", "negate"), ("0", "0"), (".", "."), ("=", "equals")],
        ]
        for row, items in enumerate(layout):
            for column, (label, action) in enumerate(items):
                self._make_button(keys, label, action, row, column)

        extras = tk.Frame(outer, bg=self.BACKGROUND)
        extras.pack(fill="x", pady=(12, 0))
        for label, value in (("√", "sqrt("), ("xʸ", "^"), ("!", "!"), ("π", "Pi"), ("e", "e")):
            button = self._button(extras, label, lambda item=value: self._insert(item), compact=True)
            button.pack(side="left", fill="x", expand=True, padx=3)

    def _button(self, parent, label, command, compact=False, accent=False):
        background = self.EQUALS if accent else self.KEY
        hover = self.EQUALS if accent else self.KEY_HOVER
        button = tk.Button(
            parent,
            text=label,
            command=command,
            bg=background,
            fg=self.TEXT,
            activebackground=hover,
            activeforeground=self.TEXT,
            relief="flat",
            bd=0,
            font=("Segoe UI", 11 if compact else 14, "bold" if accent else "normal"),
            cursor="hand2",
            takefocus=True,
        )
        button.bind("<Enter>", lambda _event: button.configure(bg=hover))
        button.bind("<Leave>", lambda _event: button.configure(bg=background))
        return button

    def _make_button(self, parent, label, action, row, column):
        if action == "clear":
            command = self._clear
        elif action == "delete":
            command = self._delete
        elif action == "equals":
            command = self._calculate
        elif action == "negate":
            command = self._negate
        else:
            command = lambda value=action: self._insert(value)

        button = self._button(parent, label, command, accent=(action == "equals"))
        button.grid(row=row, column=column, sticky="nsew", padx=4, pady=4)

    def _insert(self, value):
        self.status.set("Ready")
        self.status_label.configure(fg=self.MUTED)
        self.display.insert(tk.INSERT, value)
        self.display.focus_set()

    def _format_text(self, text):
        text = text.replace("sqrt(", "√(")
        text = text.replace("x", "×")
        text = text.replace("/", "÷")
        for spelling in ("Pi", "pi", "PI", "pI"):
            text = text.replace(spelling, "π")
        superscript = dict(zip("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))
        formatted = []
        index = 0
        while index < len(text):
            if text[index] == "^":
                end = index + 1
                if end < len(text) and text[end] == "-":
                    end += 1
                digits_start = end
                while end < len(text) and text[end].isdigit():
                    end += 1
                if end > digits_start:
                    formatted.extend(superscript.get(char, char) for char in text[index + 1:end])
                    index = end
                    continue
            formatted.append(text[index])
            index += 1
        return "".join(formatted)

    def _format_expression(self, *_):
        if self.formatting:
            return

        text = self.expression.get()
        formatted = self._format_text(text)
        if formatted == text:
            return

        cursor = self.display.index(tk.INSERT)
        new_cursor = len(self._format_text(text[:cursor]))

        self.formatting = True
        self.expression.set(formatted)
        self.display.icursor(new_cursor)
        self.formatting = False

    def _prepare_source(self, text):
        text = text.replace("√(", "sqrt(")
        text = text.replace("×", "*")
        text = text.replace("÷", "/")
        text = text.replace("π", "Pi")
        superscript = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-"))
        source = []
        index = 0
        while index < len(text):
            if text[index] in superscript and (index == 0 or text[index - 1] not in superscript):
                source.append("**")
                while index < len(text) and text[index] in superscript:
                    source.append(superscript[text[index]])
                    index += 1
                continue
            source.append(text[index])
            index += 1
        text = "".join(source)
        text = text.replace("^", "**")

        missing_parentheses = text.count("(") - text.count(")")
        if missing_parentheses > 0:
            text += ")" * missing_parentheses

        return text

    def _clear(self):
        self.expression.set("")
        self.status.set("Ready")
        self.status_label.configure(fg=self.MUTED)
        self.display.focus_set()

    def _delete(self):
        cursor = self.display.index(tk.INSERT)
        if cursor > 0:
            self.display.delete(cursor - 1)
        self.display.focus_set()

    def _negate(self):
        current = self.expression.get()
        if current:
            self.expression.set(current[1:] if current.startswith("-") else f"-{current}")
            self.display.icursor(tk.END)
        else:
            self._insert("-")
        self.display.focus_set()

    def _calculate_event(self, _event):
        self._calculate()
        return "break"

    def _calculate(self):
        try:
            # source is the input
            source = self._prepare_source(self.expression.get().strip())
            if not source:
                return
            result = calculate(shunting_yard(tokenize(source)))
            if isinstance(result, float) and result.is_integer():
                rendered = str(int(result))
            else:
                rendered = f"{result:.12g}" if isinstance(result, float) else str(result)
            self.expression.set(rendered)
            self.status.set("Calculated")
            self.status_label.configure(fg=self.ACCENT)
            self.display.icursor(tk.END)
        except ZeroDivisionError:
            self.status.set("Cannot divide by zero.")
            self.status_label.configure(fg=self.ERROR)
        except OverflowError:
            self.status.set("The result is too large to calculate.")
            self.status_label.configure(fg=self.ERROR)
        except ArithmeticError:
            self.status.set("This calculation is outside the supported range.")
            self.status_label.configure(fg=self.ERROR)
        except IndexError:
            self.status.set("Check the expression for a missing number or operator.")
            self.status_label.configure(fg=self.ERROR)
        except ValueError as error:
            if "Mismatch Parentheses" in str(error):
                message = "Check that the parentheses are balanced."
            elif "Unknown operator" in str(error):
                message = "This expression contains an unsupported operator."
            else:
                message = "Check the number and function inputs."
            self.status.set(message)
            self.status_label.configure(fg=self.ERROR)
        self.display.focus_set()

