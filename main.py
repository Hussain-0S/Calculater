import tkinter as tk

from Frontend.app import CalculatorApp


def main():
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
