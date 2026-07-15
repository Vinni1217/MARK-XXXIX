import sys
from dotenv import load_dotenv
from PyQt6.QtWidgets import QApplication

from ui.main_window import MainWindow

load_dotenv()  # reads .env for GEMINI_API_KEY / OPENROUTER_API_KEY

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
