from estudiante import Estudiante
from docente import Docente

estudiante=Estudiante("Veronica", "Chimbo", "1105050775","0997258868","vpchimboc@gmail.com", 35,"Rafael María Arizaga","TDSU", [10,8,9,7,6])
print(estudiante.validar_edad())
print(estudiante)
docente=Docente("Veronica", "Chimbo", "1105050775","0997258868","vpchimboc@gmail.com", 35,"Rafael María Arizaga","POO II",7)
print(docente.validar_edad())
docente.calcular_salario
print(docente)