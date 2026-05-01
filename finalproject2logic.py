from __future__ import annotations
from typing import List
import csv
from pathlib import Path

from PyQt6.QtWidgets import QWidget, QLineEdit, QMessageBox, QVBoxLayout, QTextEdit
from PyQt6.QtGui import QColor, QPalette

from finalproject2gui import Ui_MainWindow

RESULTS_FILE = Path("student_results.csv")


class CSVViewer(QWidget):
    def __init__(self, csv_path: Path):
        super().__init__()
        self.setWindowTitle("Saved Student Results")
        self.resize(500, 400)

        layout = QVBoxLayout(self)

        self.text = QTextEdit()
        self.text.setReadOnly(True)
        layout.addWidget(self.text)

        # Load CSV content
        if csv_path.exists():
            with csv_path.open("r", encoding="utf-8") as f:
                self.text.setText(f.read())
        else:
            self.text.setText("No CSV file found.")


class Logic(QWidget, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Ensure score_boxes exists
        self.score_boxes = []

        # Connect buttons
        self.button_generate.clicked.connect(self.generate_score_boxes)
        self.button_submit.clicked.connect(self.process_student)
        self.button_view_csv.clicked.connect(self.open_csv_viewer)
        self.button_clear_csv.clicked.connect(self.clear_csv)


        # Keep layout stable
        self.layout.addStretch()

    def open_csv_viewer(self):
        self.viewer = CSVViewer(RESULTS_FILE)
        self.viewer.show()

    # -----------------------------
    # CREATE SCORE BOXES
    # -----------------------------
    def generate_score_boxes(self):
        attempts_text = self.attempts_input.text().strip()

        if not attempts_text.isdigit():
            QMessageBox.warning(self, "Error", "Attempts must be an integer")
            return

        attempts = int(attempts_text)

        if attempts < 1 or attempts > 4:
            QMessageBox.warning(self, "Error", "Attempts must be between 1 and 4")
            return

        # Clear old boxes
        for box in self.score_boxes:
            box.deleteLater()
        self.score_boxes.clear()

        # Create new boxes
        for i in range(attempts):
            box = QLineEdit()
            box.setPlaceholderText(f"Score {i+1}")
            self.scores_layout.addWidget(box)
            self.score_boxes.append(box)

        

    # -----------------------------
    # GRADE CALCULATION
    # -----------------------------
    def get_grade(self, score: int, best: int) -> str:
        if score >= best - 10:
            return "A"
        if score >= best - 20:
            return "B"
        if score >= best - 30:
            return "C"
        if score >= best - 40:
            return "D"
        return "F"

    # -----------------------------
    # SAVE TO CSV
    # -----------------------------
    def save_student(self, name: str, scores: List[int], grade: str):
        try:
            with RESULTS_FILE.open("a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([name] + scores + [grade])
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # -----------------------------
    # PROCESS STUDENT
    # -----------------------------
    def process_student(self):
        name = self.name_input.text().strip()

        if name == "":
            QMessageBox.warning(self, "Error", "Name cannot be empty")
            return

        if len(self.score_boxes) == 0:
            QMessageBox.warning(self, "Error", "Generate score boxes first")
            return

        scores = []
        for box in self.score_boxes:
            text = box.text().strip()

            # If empty, treat as 0
            if text == "":
                scores.append(0)
                continue

            # Non-integer check
            if not text.isdigit():
                QMessageBox.warning(self, "Error", "Scores must be integers")
                return

            val = int(text)

            # Range check
            if not (0 <= val <= 100):
                QMessageBox.warning(self, "Error", "Scores must be 0–100")
                return

            scores.append(val)

        # Auto-fill missing scores with 0 until we have 4
        while len(scores) < 4:
            scores.append(0)

        best = max(scores)
        grade = self.get_grade(best, best)

        QMessageBox.information(
            self,
            "Student Result",
            f"Name: {name}\nScores: {scores}\nFinal Grade: {grade}"
        )

        self.save_student(name, scores, grade)

        # Clear inputs after submit
        self.name_input.clear()
        self.attempts_input.clear()
        for box in self.score_boxes:
            box.clear()
                
            # Remove score boxes 
            for box in self.score_boxes:
                box.deleteLater()
            self.score_boxes.clear()
        
    def clear_csv(self):
        # Ask user to confirm
        reply = QMessageBox.question(
            self,
            "Confirm Clear",
            "Are you sure you want to clear all saved results?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.No:
            return

        try:
            # Rewrite the CSV with only a header row
            with RESULTS_FILE.open("w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Name", "Score1", "Score2", "Score3", "Score4", "Grade"])

            QMessageBox.information(self, "Cleared", "CSV file has been cleared")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not clear CSV:\n{e}")



