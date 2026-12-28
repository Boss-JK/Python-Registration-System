# Importing packages
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Setting the title of the window
        self.setWindowTitle('Registration Application')

        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout(container)

        # Created a label called Hello World and it is played in the center
        label1 = QLabel ('Hello World')
        label1.setAlignment(Qt.AlignCenter)

        label2 = QLabel ('Hello World 2')
        label2.setAlignment(Qt.AlignCenter)

        label3 = QLabel ('Hello World 3')
        label3.setAlignment(Qt.AlignCenter)

        label4 = QLabel ('Hello World 4')
        label4.setAlignment(Qt.AlignCenter)

        layout.addWidget(label1)
        layout.addWidget(label2)
        layout.addWidget(label3)
        layout.addWidget(label4)

app = QApplication()

window = MainWindow()
window.show()


app.exec()