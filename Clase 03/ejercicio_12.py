"""
Lista de python - Participación
"""
"""
Requisitos:
- Crear dos listas vacías
- Agregar los datos de nombre, apellido paterno, edad y profesión para ambas listas
- Obtener y mostrar la suma de las edades de ambas listas
- Sumar las listas y mostrar el resultado en la terminar
- Mostrar de forma inversa la suma de ambas listas)
 -Actualizar la nueva lista eliminando la edad de la primera y el apellido del segundo
(Utilizar cualquiera de los métodos de eliminación)
- Actualizar la profesión del segundo usuario
"""

#Crear dos listas vacías
persona_1=[]
persona_2=[]
#Agregar los datos de nombre, apellido paterno, edad y profesión para ambas listas
persona_1.append("Juana")
persona_1.append("Roman")
persona_1.append(30)
persona_1.append("enfermera")

persona_2.append("Carlos")
persona_2.append("Torres")
persona_2.append(25)
persona_2.append("ingeniero")

#Obtener y mostrar la suma de las edades de ambas listas
suma_edades = persona_1[2] + persona_2[2]
print("Suma de edades:", suma_edades)
# Sumar las listas y mostrar el resultado en la terminar
suma_lista=persona_1+persona_2
print("suma de listas:", suma_lista)

# Mostrar de forma inversa la suma de ambas listas
suma_inversa=suma_lista[::-1]
print("suma de listas inversa:", suma_inversa)

# Actualizar la nueva lista eliminando la edad de la primera y el apellido del segundo
suma_lista.pop(2)
suma_lista.pop(4)
print("Lista después de eliminar:", suma_lista)

#Actualizar la profesión del segundo usuario
suma_lista[5]="arquitecto"



