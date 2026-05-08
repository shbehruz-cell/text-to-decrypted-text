# Bu text ni shifrlab beradigan kod , bunda 3 xil funksiya 1- text to decrypt bu textni shiflash uchu hizmat qiladigan qismi 2-decrypt to text bu shifrlangandan oddiy textga otkazib beradigan
# ikkalasi ham natijani list ichida korinadi sababi chiroyli korinishi uchun va 1-2 sababi bor
#3-alphabet bu qaysi harfni qaysi harfga shifrlashni korsatib turadigan qismi

# malumotlar data.jsonda saqlangan men desktopdan yangi fayl ochib ichiga bu kodlarni yozganim uchun datada muammo bolmadi biron faylni ichiga ochganimda 1ta oldingi faylda turardi 

#  ^^^^ oldingi safargiday jsonda muammo deb qaytarib yubormang  :) 




from PyQt5.QtWidgets import *
from text import textwin
from decrypt import dewin
from alphabet import alphabetwin
class mainwin(QWidget):
    def __init__(self):
        super().__init__()

        self.v_main = QVBoxLayout()

        self.btn_text = QPushButton("Text to decrypt")
        self.btn_text.clicked.connect(self.text)
        self.btn_decrypt = QPushButton("Decrypt to Text")
        self.btn_decrypt.clicked.connect(self.decrypt)
        self.btn_alphabet = QPushButton("Alphabet")
        self.btn_alphabet.clicked.connect(self.alphabet)
        self.btn_exit = QPushButton("Exit")
        self.btn_exit.clicked.connect(exit)

        self.v_main.addWidget(self.btn_text)
        self.v_main.addWidget(self.btn_decrypt)
        self.v_main.addWidget(self.btn_alphabet)
        self.v_main.addWidget(self.btn_exit)

        self.setLayout(self.v_main)


    def text(self):
        self.hide()
        self.wint = textwin(self)
        self.wint.show()
    def decrypt(self):
        self.hide()
        self.decwin = dewin(self)
        self.decwin.show()
    def alphabet(self):
        self.hide()
        self.alph = alphabetwin(self)
        self.alph.show()

app = QApplication([])
win = mainwin()
win.show()
app.exec_()


