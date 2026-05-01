from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTextEdit
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt


class Ui_MainWindow(object):
    def setupUi(self, MainWindow: QWidget):
        MainWindow.setStyleSheet("")
        MainWindow.setWindowTitle("Student Grading System")
        MainWindow.resize(500, 300)

        self.layout = QVBoxLayout(MainWindow)

        # Title
        self.title_label = QLabel("GRADING APPLICATION")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        self.title_label.setFont(title_font)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.title_label)

        # Student name
        name_layout = QHBoxLayout()
        self.name_label = QLabel("Student Name:")
        self.name_input = QLineEdit()
        name_layout.addWidget(self.name_label)
        name_layout.addWidget(self.name_input)
        self.layout.addLayout(name_layout)

        # Attempts
        attempts_layout = QHBoxLayout()
        self.attempts_label = QLabel("Number of Attempts:")
        self.attempts_input = QLineEdit()
        attempts_layout.addWidget(self.attempts_label)
        attempts_layout.addWidget(self.attempts_input)
        self.layout.addLayout(attempts_layout)

        # Score inputs (dynamic)
        self.score_boxes = []
        self.scores_layout = QVBoxLayout()
        self.layout.addLayout(self.scores_layout)

        # Button to generate score boxes
        self.button_generate = QPushButton("Generate Score Boxes")
        self.layout.addWidget(self.button_generate)

        # Submit button
        self.button_submit = QPushButton("SUBMIT")
        self.layout.addWidget(self.button_submit)
        
        # View CSV button
        self.button_view_csv = QPushButton("VIEW SAVED RESULTS")
        self.layout.addWidget(self.button_view_csv)
        
        # Clear CSV button
        self.button_clear_csv = QPushButton("CLEAR SAVED RESULTS")
        self.layout.addWidget(self.button_clear_csv)



