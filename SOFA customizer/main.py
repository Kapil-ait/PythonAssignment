"""Application entry point for the Sofa Customizer Management System."""

from pathlib import Path
import sys


APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

import customtkinter as ctk

from ui.login.login_ui import LoginUI


def main():
    window = ctk.CTk()
    window.title("Sofa Customizer Management System")
    window.geometry("1000x650")

    LoginUI(window)
    window.mainloop()


if __name__ == "__main__":
    main()
