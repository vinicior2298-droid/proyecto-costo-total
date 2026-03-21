def promedio_notas (nota_1,nota_2,nota_3):
    total = (nota_1 + nota_2 + nota_3) / 3
    return total 

n1 = float(input("Ingrese la primera nota: "))
n2 =  float(input("Ingrese la primera nota: "))
n3 = float(input("Ingrese la primera nota: "))

respuesta = promedio_notas (n1, n2, n3)

print (f"Su promedio es: {respuesta:.2f}")