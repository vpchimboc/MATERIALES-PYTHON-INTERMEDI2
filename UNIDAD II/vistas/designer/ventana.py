import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidget, QTableWidgetItem
from PyQt6.uic import loadUi

# Carpeta donde está este archivo .py (y el .ui, y el logo)
CARPETA = Path(__file__).parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        # Ruta completa al .ui: funciona desde cualquier carpeta
        loadUi(str(CARPETA / "ventana_secundaria.ui"), self)
        # Señal → función: al hacer clic en GUARDAR se ejecuta mostrarMensaje
        self.btnGuardar.clicked.connect(self.mostrarMensaje)
        self.btn_eliminar.clicked.connect(self.limpiarCampos)
        self.cbx_estado_civil.addItems(["Seleccionar Opción", "Casado", "Soltero", "Viudo", "Divorciado", "Unión Libre"])
        self.tabla.setColumnCount(8)  # 8 columnas
        self.tabla.setHorizontalHeaderLabels(["Nombres", "Apellidos", "Cédula", "Celular", "Dirección", "Estado Civil", "Género", "Acepta Términos"])
    #para botones como enviar mensaje
    def mostrarMensaje(self):
        nombre=self.txt_nombre.text()
        apellido=self.txt_apellido.text()
        cedula=self.txt_cedula.text()
        celular=self.txt_celular.text()
        direccion=self.txt_direccion.toPlainText()
        estado_civil=self.cbx_estado_civil.currentText()
            #Crear una variable fila que obtenga el número de filas de la tabla que deviuelve fila=tabla.rowCount()
        fila=self.tabla.rowCount()
        #QUe se agregue una fila a la tabla y se llenen los datos
        self.tabla.insertRow(fila)
        self.tabla.setItem(fila, 0, QTableWidgetItem(nombre))
        self.   tabla.setItem(fila, 1, QTableWidgetItem(apellido))
        self.tabla.setItem(fila, 2, QTableWidgetItem(cedula))
        self.tabla.setItem(fila, 3, QTableWidgetItem(celular))
        self.tabla.setItem(fila, 4, QTableWidgetItem(direccion))
        self.tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
        genero=""
        if self.rb_masculino.isChecked():
            genero="Masculino"
        elif self.rb_femenino.isChecked():
                genero="Femenino"
                
        ternimos=self.chebx_terminos.isChecked()
        self.tabla.setItem(fila, 6, QTableWidgetItem(genero))
        self.tabla.setItem(fila, 7, QTableWidgetItem(str(ternimos)))
        QMessageBox.information(self, "Información", "El usuario guardado correctamente")

    def limpiarCampos(self):
        self.txt_nombre.clear()
        self.txt_apellido.clear()
        self.txt_cedula.clear()
        self.txt_celular.clear()
        self.txt_direccion.clear()
        self.cbx_estado_civil.setCurrentIndex(0)
        self.rb_masculino.setChecked(False)
        self.rb_femenino.setChecked(False)
        self.chebx_terminos.setChecked(False)

app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())

