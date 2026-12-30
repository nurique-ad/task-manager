from PySide6.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from db import init_db, get_tasks, add_task, delete_task, toggle_done
from ui_form import Ui_MainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowIcon(QIcon("icon.png"))
        header = self.ui.tableTasks.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.ui.tableTasks.verticalHeader().setVisible(False)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2b2b2b;
            }
            QLineEdit {
                background-color: #3c3f41;
                color: #e0e0e0;
                border: 1px solid #555;
                border-radius: 4px;
                padding: 6px;
                font-size: 14px;
            }
            QPushButton {
                background-color: #4a90d9;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 6px 14px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #5aa0e9;
            }
            QPushButton:pressed {
                background-color: #3a80c9;
            }
            QTableWidget {
                background-color: #3c3f41;
                color: #e0e0e0;
                gridline-color: #555;
                font-size: 13px;
                font-family: "Segoe UI Symbol", "DejaVu Sans", "Arial Unicode MS";
            }
            QHeaderView::section {
                background-color: #4a4a4a;
                color: #e0e0e0;
                padding: 4px;
                border: 1px solid #555;
            }
            QTableCornerButton::section {
                background-color: #4a4a4a;
                border: 1px solid #555;
            }
        """)
        self.load_tasks()
        self.ui.btnAdd.clicked.connect(self.on_add)
        self.ui.btnDelete.clicked.connect(self.on_delete)
        self.ui.btnDone.clicked.connect(self.on_done)

    def load_tasks(self):
        self.ui.tableTasks.setRowCount(0)
        tasks = get_tasks()
        for row, (task_id, text, done, created_at) in enumerate(tasks):
            self.ui.tableTasks.insertRow(row)

            item_text = QTableWidgetItem(text)
            item_text.setData(Qt.UserRole, task_id)
            self.ui.tableTasks.setItem(row, 0, item_text)

            self.ui.tableTasks.setItem(row, 1, QTableWidgetItem(created_at))

            status = "✓" if done else "☐"
            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignCenter)
            self.ui.tableTasks.setItem(row, 2, status_item)

    def on_add(self):
        text = self.ui.lineEdit.text().strip()
        if not text:
            return
        add_task(text)
        self.ui.lineEdit.clear()
        self.load_tasks()

    def on_delete(self):
        row = self.ui.tableTasks.currentRow()
        if row < 0:
            return
        item = self.ui.tableTasks.item(row, 0)
        if item is None:
            return
        task_id = item.data(Qt.UserRole)
        delete_task(task_id)
        self.load_tasks()

    def on_done(self):
        row = self.ui.tableTasks.currentRow()
        if row < 0:
            return
        item = self.ui.tableTasks.item(row, 0)
        if item is None:
            return
        task_id = item.data(Qt.UserRole)
        toggle_done(task_id)
        self.load_tasks()


if __name__ == "__main__":
    init_db()
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()
