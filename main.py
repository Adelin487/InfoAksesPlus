import sys

from PySide6.QtWidgets import QApplication

from app.controllers.main_controller import MainController
from app.views.main_app_window import MainWindow


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    controller = MainController(window)

    # penting: supaya tombol STT/TTS/OCR bisa memanggil method controller
    window.controller = controller

    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()