from PyQt5.QtWidgets import (
    QWidget,
    QFormLayout,
    QApplication,
    QLineEdit,
    QPushButton,
    QMessageBox,QLabel
)
import json
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
import sys


class Qurilma(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Yangi qurilma qo'shish ilovasi")
        self.setGeometry(200, 200, 450, 350)
        self.layout = QFormLayout()
        self.setWindowIcon(QIcon(r"C:\Users\ASUS\Pictures\icon2.jpg"))

        self.title=QLabel("Add New Devise App")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setStyleSheet("color: blue; font-size: 25px; ")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Qurilma nomini kiriting...")
        self.brand_input = QLineEdit()
        self.brand_input.setPlaceholderText("Brend...")
        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("Narx ( 12345 )...")
        self.type_input = QLineEdit()
        self.type_input.setPlaceholderText("Turi...")
        self.add_button = QPushButton("Qo'shish")
        self.add_button.clicked.connect(self.qoshish)
    

        self.layout.addRow(self.title)
        self.layout.addRow("Devices name : ", self.name_input)
        self.layout.addRow("Brend: ", self.brand_input)
        self.layout.addRow("Price: ",self.price_input)
        self.layout.addRow("Type: ", self.type_input)
        self.layout.addRow(self.add_button)

        
      

        self.setLayout(self.layout)

    def qoshish(self):
        nom=self.name_input.text()
        brend=self.brand_input.text()
        price=self.price_input.text().replace(",",".")
        turi=self.type_input.text()
        if nom=="":
            QMessageBox.critical(self, "Ogohlantirish","❌Iltimos qurilma nomini kiriting...")
            return
        if brend=="":
            QMessageBox.critical(self, "Ogohlantirish","❌Iltimos qurilma brendini kiriting...")
            return
        if price=="":
            QMessageBox.critical(self, "Ogohlantirish","❌Iltimos qurilma narxini kiriting...")
            return
        try:
            float(price)
        except ValueError:
            QMessageBox.critical(self, "Ogohlantirish","❌Narx raqam bo'lishi kerak!")
            return


        if turi=="":
            QMessageBox.critical(self, "Ogohlantirish","❌Iltimos qurilma turini kiriting...")
            return
        try:
            with open("devises.json", "r", encoding="utf-8") as file:
                baza=json.load(file)
        except FileNotFoundError:
            baza=[]

        baza.append({ "name": nom,  "brand": brend, "price": price,  "type": turi})      
        with open("devises.json", "w", encoding="utf-8") as f:
            json.dump(baza, f, indent=4)
            QMessageBox.information(self, "Infomation","Qurilma muvaffaqiyatli qo'shildi!")
            self.name_input.clear()
            self.brand_input.clear()
            self.price_input.clear()
            self.type_input.clear()

        
        


app = QApplication(sys.argv)
app.setStyle("Fusion")
window = Qurilma()
window.show()
app.exit(app.exec_())
