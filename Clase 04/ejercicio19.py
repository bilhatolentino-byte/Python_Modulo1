"""
Uso de cond. if"""
"""
Uso de if ternarios
Requisitos:
- Ingresar por teclado el sueldo del empleado
- Si el sueldo es mayor que 4000, imprimir "Su sueldo no tiene bonificación"
- Caso contrario indicar: "Su sueldo tiene bonificación este año y será de :
sueldo_final", sueldo_final = sueldo + 20% * sueldo
"""
sueldo=float(input("Ingrese su sueldo: "))
if sueldo > 4000:
    print(f"Su sueldo no tiene bonificación")

elif sueldo < 0:
    print(f"Ingrese un sueldo correcto")
else:
    sueldo_final = sueldo + 0.20 * sueldo
    print(f"Su sueldo tiene bonificación este año y será de: {sueldo_final:.2f}")

