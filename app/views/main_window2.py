from PySide6.QtWidgets import QMainWindow
from PySide6.QtUiTools import loadUi
from app.controllers.main_controller import MainController

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("ui/main_window.ui", self)

        self.controller = MainController(self)

        # STEP 6 — STATUS BAR
        self.statusBar().showMessage("Aplikasi siap digunakan")
