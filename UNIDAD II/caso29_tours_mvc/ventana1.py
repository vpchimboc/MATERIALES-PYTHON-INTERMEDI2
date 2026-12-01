import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QLineEdit,QPushButton,QTableWidget
app=QApplication(sys.argv)
ventana=QMainWindow()
ventana.setWindowTitle("Tours Cuenca")
ventana.resize(400,200)
ventana.show()
sys.exit(app.exec())

class VistaToursGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tours Cuenca Colonial")
        self.size(720,480)
        #-------------1. Crear los componentes(Widgets)-------
        titulo=QLabel("TOURS CUENCA COLONIAL")
        titulo.setStyleSheet("font-size: 20px; font-weght: bold; color: #161A33")

        self.txt_nombre=QLineEdit()
        self.txt_precio=QLineEdit()
        self.txt_cupos=QLineEdit()
        self.btn_registrar=QPushButton("Registrar tour2")

        self.codigo=QLineEdit()
        self.cantidad=QLineEdit()
        self.reservar=QPushButton("Reservar Cupos")

        self.tabla=QTableWidget(0,4)
        



        