"""
El centro de edcucacion duoc los acaba de contratar para realizar un nuevo sistema calificacion 
parar sus estudiantes, debe tener asignaturas parar registrar: matematica 1,
fundamentos de programacion, devops, inteligencia artificial, ciencia de datos. 
El docente debe introducir las calificaciones de cada una de las asignaturas, 
debe ser capaz de consultar sus clificaciones, y calcular el promedio, 
el programa tiene que tener manejos de errores 
ej: que si hay q poner del 1 al 100 y pone 200 pues que este mal.

"""

print (" --Sistema de calificaiones Duoc UC--")
print()

nombre_de_estudiante = input("ingrese el nombre del estudiante: ")

nota_valida = False
while not nota_valida:
    try:
        nota1 = float(input("ingrese la calificacion de matematica 1: (1-7) : "))
        if nota1 < 1 or nota1 > 7:
            print("Error: la calificacion debe estar entre 1 y 7")
            print("Intentelo de nuevo")
        else:
            nota_valida = True
    except ValueError:
        print("ERROR: debe ingresar un numero valido")
        print("Intente de nuevo: ") 

nota_valida = False
while not nota_valida:
    try:
        nota2 = float(input("ingrese la calificacion de fundamentos de programacion: (1-7) : "))
        if nota2 < 1 or nota2 > 7:
            print("Error: la calificacion debe estar entre 1 y 7")
            print("Intentelo de nuevo")
        else:
            nota_valida = True
    except ValueError:
        print("ERROR: debe ingresar un numero valido")
        print("Intente de nuevo: ") 

nota_valida = False
while not nota_valida:
    try:
        nota3 = float(input("ingrese la calificacion de devops: (1-7) : "))
        if nota3 < 1 or nota3 > 7:
            print("Error: la calificacion debe estar entre 1 y 7")
            print("Intentelo de nuevo")
        else:
            nota_valida = True
    except ValueError:
        print("ERROR: debe ingresar un numero valido")
        print("Intente de nuevo: ") 

nota_valida = False
while not nota_valida:
    try:
        nota4 = float(input("ingrese la calificacion de inteligencia artificial: (1-7) : "))
        if nota4 < 1 or nota4 > 7:
            print("Error: la calificacion debe estar entre 1 y 7")
            print("Intentelo de nuevo")
        else:
            nota_valida = True
    except ValueError:
        print("ERROR: debe ingresar un numero valido")
        print("Intente de nuevo: ") 

nota_valida = False
while not nota_valida:
    try:
        nota5 = float(input("ingrese la calificacion de ciencia de datos: (1-7) : "))
        if nota5 < 1 or nota5 > 7:
            print("Error: la calificacion debe estar entre 1 y 7")
            print("Intentelo de nuevo")
        else:
            nota_valida = True
    except ValueError:
        print("ERROR: debe ingresar un numero valido")
        print("Intente de nuevo: ") 
    
promedio = (nota1 + nota2 + nota3 + nota4 + nota5) /5

print()
print("-Resultados-")
print(f"Estudiante: {nombre_de_estudiante}")
print(f"Matematica 1: {nota1}")
print(f"Fundamentos de programacion: {nota2}")
print(f"Devops: {nota3}")
print(f"Inteligencia artificial: {nota4}")
print(f"Ciencia de Datos: {nota5}")
print(f"Promedio final: {promedio:.2f}")

if promedio >= 4:
    print("Estado: APROBADO ")
else:   
    print("Estado: REPROBADO ")