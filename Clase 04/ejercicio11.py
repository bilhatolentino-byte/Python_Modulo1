"""
Intervención

R
- Dentro de una empresa se vaa solicitar pedir el nombre y apelldio del empleado (input)
- Distrito de residencia ingresado por teclado
- Sueldo y cálculo del bono final de año, que será el triple del sueldo mensual menos el 10% del sueldo
- Todos estos datos se van a ingresar a un diccionario
- Asignar a 3 variables los valores del diccionario
- Mostrar por la terminal (output) el mensaje de: "'Nombre' 'Apellido',
recibirá 'bono' soles de fin de año"
"""
nombre=input("Ingrese su nombre: ")
apellido=input("Ingrese su apellido: ")

sueldo=float(input("Ingrese su sueldo: "))
bono=3*sueldo-0.1*sueldo

base_datos = {"nombre":nombre, "apellido": apellido, "distrito": "Ventanilla", "sueldo":sueldo, "bono":bono}


print(f"{base_datos['nombre']} {base_datos['apellido']},recibirá {base_datos['bono']} soles este fin de año")