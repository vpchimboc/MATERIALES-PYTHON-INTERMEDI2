
# ==========================================
# SISTEMA DE REGISTRO DE SOCIOS - COOPERATIVA
# ==========================================

# 1. Importar la biblioteca sys
import sys

# 2. Importar los componentes necesarios de PyQt6
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QLineEdit, QTextEdit,
    QComboBox, QCheckBox, QRadioButton,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QFormLayout, QTableWidget, QTableWidgetItem,
    QMessageBox
)

# ==========================================
# 3. Crear la aplicación y ventana principal
# ==========================================

# Crear la aplicación gráfica
app = QApplication(sys.argv)

# Crear la ventana principal
ventana = QMainWindow()

# Establecer el título de la ventana
ventana.setWindowTitle("Cooperativa - Registro de Socios")

# Establecer el tamaño de la ventana
ventana.resize(750, 650)

# ==========================================
# 4. Crear el contenedor principal
# ==========================================

# Crear un contenedor para los componentes
contenedor = QWidget()

# Crear el Layout vertical principal
columna = QVBoxLayout()

# ==========================================
# 5. QLabel: Título de la aplicación
# ==========================================

# Crear una etiqueta con el título
lbl_titulo = QLabel("REGISTRO DE SOCIOS")

# Agregar el título al Layout
columna.addWidget(lbl_titulo)

# ==========================================
# 6. QLineEdit: Cajas de texto
# ==========================================

# Crear una caja para ingresar la cédula
txt_cedula = QLineEdit()

# Mostrar un mensaje de ayuda
txt_cedula.setPlaceholderText("Ingrese la cédula")

# Crear una caja para ingresar el nombre
txt_nombre = QLineEdit()

# Mostrar un mensaje de ayuda
txt_nombre.setPlaceholderText("Ingrese el nombre")

# ==========================================
# 7. QTextEdit: Área de texto
# ==========================================

# Crear un área para ingresar la dirección
txt_direccion = QTextEdit()

# Establecer el texto de ayuda
txt_direccion.setPlaceholderText("Ingrese la dirección")

# Establecer una altura aproximada
txt_direccion.setMaximumHeight(60)

# ==========================================
# 8. QComboBox: Lista desplegable
# ==========================================

# Crear una lista desplegable
cmb_tipo = QComboBox()

# Agregar las opciones de tipo de cuenta
cmb_tipo.addItems(["Ahorros", "Corriente"])

# ==========================================
# 9. QCheckBox: Casilla de selección
# ==========================================

# Crear una casilla de aceptación
chk_terminos = QCheckBox("Acepto los términos y condiciones")

# ==========================================
# 10. QRadioButton: Opciones de selección
# ==========================================

# Crear la opción masculino
rb_masculino = QRadioButton("Masculino")

# Crear la opción femenino
rb_femenino = QRadioButton("Femenino")

# Crear un Layout horizontal para las opciones
fila_genero = QHBoxLayout()

# Agregar las opciones al Layout
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

# ==========================================
# 11. QFormLayout: Organizar el formulario
# ==========================================

# Crear el formulario
formulario = QFormLayout()

# Agregar la cédula
formulario.addRow("Cédula:", txt_cedula)

# Agregar el nombre
formulario.addRow("Nombre:", txt_nombre)

# Agregar la dirección
formulario.addRow("Dirección:", txt_direccion)

# Agregar el tipo de cuenta
formulario.addRow("Tipo de cuenta:", cmb_tipo)

# Agregar las opciones de género
formulario.addRow("Género:", fila_genero)

# Agregar la aceptación de términos
formulario.addRow(chk_terminos)

# Incorporar el formulario al Layout principal
columna.addLayout(formulario)

# ==========================================
# 12. QPushButton: Botones
# ==========================================

# Crear el botón guardar
btn_guardar = QPushButton("Guardar socio")

# Crear el botón limpiar
btn_limpiar = QPushButton("Limpiar formulario")

# Crear un Layout horizontal para los botones
fila_botones = QHBoxLayout()

# Agregar los botones al Layout
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)

# Incorporar los botones al Layout principal
columna.addLayout(fila_botones)

# ==========================================
# 13. QTableWidget: Tabla de socios
# ==========================================

# Crear una tabla con 0 filas y 5 columnas
tabla = QTableWidget(0, 5)

# Definir los encabezados de la tabla
tabla.setHorizontalHeaderLabels([
    "Cédula", "Nombre", "Tipo de cuenta",
    "Género", "Dirección"
])

# Ajustar el ancho de las columnas
tabla.resizeColumnsToContents()

# Agregar la tabla al Layout principal
columna.addWidget(tabla)

# ==========================================
# 14. Función para guardar un socio
# ==========================================

def guardar_socio():

    # Obtener la cédula ingresada
    cedula = txt_cedula.text()

    # Obtener el nombre ingresado
    nombre = txt_nombre.text()

    # Obtener la dirección ingresada
    direccion = txt_direccion.toPlainText()

    # Obtener el tipo de cuenta seleccionado
    tipo = cmb_tipo.currentText()

    # Obtener el género seleccionado
    genero = ""

    if rb_masculino.isChecked():
        genero = "Masculino"

    elif rb_femenino.isChecked():
        genero = "Femenino"

    # Validar que los campos principales no estén vacíos
    if cedula == "" or nombre == "":
        QMessageBox.warning(
            ventana,
            "Advertencia",
            "Ingrese la cédula y el nombre"
        )
        return

    # Validar que se haya seleccionado un género
    if genero == "":
        QMessageBox.warning(
            ventana,
            "Advertencia",
            "Seleccione el género"
        )
        return

    # Validar la aceptación de términos
    if not chk_terminos.isChecked():
        QMessageBox.warning(
            ventana,
            "Advertencia",
            "Debe aceptar los términos y condiciones"
        )
        return

    # Obtener la cantidad actual de filas
    fila = tabla.rowCount()

    # Insertar una nueva fila en la tabla
    tabla.insertRow(fila)

    # Agregar la cédula a la tabla
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))

    # Agregar el nombre a la tabla
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))

    # Agregar el tipo de cuenta a la tabla
    tabla.setItem(fila, 2, QTableWidgetItem(tipo))

    # Agregar el género a la tabla
    tabla.setItem(fila, 3, QTableWidgetItem(genero))

    # Agregar la dirección a la tabla
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))

    # Mostrar mensaje de confirmación
    QMessageBox.information(
        ventana,
        "Registro exitoso",
        "El socio se registró correctamente"
    )

    # Limpiar el formulario después de guardar
    limpiar_formulario()


# ==========================================
# 15. Función para limpiar el formulario
# ==========================================

def limpiar_formulario():

    # Limpiar la caja de cédula
    txt_cedula.clear()

    # Limpiar la caja de nombre
    txt_nombre.clear()

    # Limpiar el área de dirección
    txt_direccion.clear()

    # Volver a la primera opción del combo
    cmb_tipo.setCurrentIndex(0)

    # Desmarcar la opción masculino
    rb_masculino.setChecked(False)

    # Desmarcar la opción femenino
    rb_femenino.setChecked(False)

    # Desmarcar la casilla de términos
    chk_terminos.setChecked(False)


# ==========================================
# 16. Conectar los botones con sus funciones
# ==========================================

# Ejecutar guardar_socio cuando se presione Guardar
btn_guardar.clicked.connect(guardar_socio)

# Ejecutar limpiar_formulario cuando se presione Limpiar
btn_limpiar.clicked.connect(limpiar_formulario)

# ==========================================
# 17. Configurar y mostrar la ventana
# ==========================================

# Asignar el Layout principal al contenedor
contenedor.setLayout(columna)

# Establecer el contenedor como elemento central
ventana.setCentralWidget(contenedor)

# Mostrar la ventana en pantalla
ventana.show()

# Ejecutar el ciclo de eventos de la aplicación
sys.exit(app.exec())
