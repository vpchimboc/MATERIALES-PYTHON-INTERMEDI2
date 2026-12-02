# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(800, 600)
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)
lbl_titulo=QLabel("Sistema de Registro de Personas")
columna.addWidget(lbl_titulo)
formulario=QFormLayout()
lHorizontal=QHBoxLayout()
lgenero=QHBoxLayout()
txt_nombre=QLineEdit()
txt_apellido=QLineEdit()
txt_cedula=QLineEdit()
txt_celular=QLineEdit()
txt_direccion=QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la Dirección")
txt_direccion.setMaximumHeight(100)
btn_guardar=QPushButton("Guardar")
btn_limpiar=QPushButton("Limpiar")
cbx_estado_civil=QComboBox()
cbx_estado_civil.addItems(["Seleccionar Opción","Casado","Soltero","Viudo","Divorciado","Unión Libre"])
rb_masculino=QRadioButton("Masculino")
rb_femenino=QRadioButton("Femenino")
chebx_terminos=QCheckBox("Acepta Términos y Condiciones")
tabla=QTableWidget(0, 8)  # 0 filas, 8 columnas
tabla.setHorizontalHeaderLabels(["Nombres", "Apellidos", "Cédula", "Celular", "Dirección", "Estado Civil", "Género", "Acepta Términos"])
def guardar():
    nombre=txt_nombre.text()
    apellido=txt_apellido.text()
    cedula=txt_cedula.text()
    celular=txt_celular.text()
    direccion=txt_direccion.toPlainText()
    estado_civil=cbx_estado_civil.currentText()
    #Crear una variable fila que obtenga el número de filas de la tabla que deviuelve fila=tabla.rowCount()
    fila=tabla.rowCount()
    print(fila)
    #QUe se agregue una fila a la tabla y se llenen los datos
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(cedula))
    tabla.setItem(fila, 3, QTableWidgetItem(celular))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
    genero=""
    if rb_masculino.isChecked():
        genero="Masculino"
    elif rb_femenino.isChecked():
        genero="Femenino"
    print(genero)
    ternimos=chebx_terminos.isChecked()
    tabla.setItem(fila, 6, QTableWidgetItem(genero))
    tabla.setItem(fila, 7, QTableWidgetItem(str(ternimos)))

    QMessageBox.information(ventana, "Información", "El usuario guardado correctamente")
    limpiar()

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_celular.clear()
    txt_direccion.clear()
    cbx_estado_civil.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chebx_terminos.setChecked(False)

btn_guardar.clicked.connect(guardar)
btn_limpiar.clicked.connect(limpiar)

formulario.addRow(QLabel("Nombres:"),txt_nombre )
formulario.addRow(QLabel("Apellidos:"),txt_apellido )
formulario.addRow(QLabel("Cédula:"),txt_cedula )
formulario.addRow(QLabel("Celular:"),txt_celular )
formulario.addRow(QLabel("Dirección:"),txt_direccion )
formulario.addRow(QLabel("Estado Civil:"), cbx_estado_civil )
lgenero.addWidget(rb_masculino)
lgenero.addWidget(rb_femenino)
formulario.addRow(QLabel("Género:"), lgenero )
columna.addLayout(formulario)
lHorizontal.addWidget(btn_guardar)
lHorizontal.addWidget(btn_limpiar)

columna.addWidget(chebx_terminos)
columna.addLayout(lHorizontal)
columna.addWidget(tabla)
# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
