from random import randint

max_videojuegos = 60
max_paises = 12

def cantidad_min_max(videojuegos, paises):
    while videojuegos <= 0 or videojuegos > max_videojuegos:
        print("Cantidad incorrecta, intenta nuevamente.")
        videojuegos = int(input("Ingrese la cantidad de videojuegos: "))

    while paises <= 0 or paises > max_paises:
        print("Cantidad incorrecta, intenta nuevamente.")
        paises = int(input("Ingrese la cantidad de países: "))
    return videojuegos, paises

def crear_videojuegos(videojuegos):

    lista_videojuegos = []
    for i in range(videojuegos):
        nombre = input("Ingrese el nombre del videojuego: ")
        lista_videojuegos.append(nombre)
    return lista_videojuegos

def crear_paises(paises):
    lista_paises = []
    for i in range(paises):
        nombre = input("Ingrese el nombre del país: ")
        lista_paises.append(nombre)
        
    return lista_paises

def generar_ventas(videojuegos, paises):
    ventas = []
    
    for f in range(videojuegos):
        fila = []
        for c in range(paises):
            fila.append(randint(500, 45000))
        ventas.append(fila)
        
    return ventas

def copiar_matriz(ventas):
    copia = []
    
    for f in range(len(ventas)):
        fila = []
        for c in range(len(ventas[f])):
            fila.append(ventas[f][c])
        copia.append(fila)
        
    return copia

def mostrar_ventas(ventas, lista_videojuegos, lista_paises):
    ancho = 15
    
    print("================ MATRIZ DE VENTAS ================")
    print()
    
    print(f"{'VIDEOJUEGO':<{ancho}}", end="")
    
    for pais in lista_paises:
        print(f"{pais:<{ancho}}", end=" ")
    print()
    print("-" * ancho * (len(lista_paises) + 1))
    
    for f in range(len(lista_videojuegos)):
        print(f"{lista_videojuegos[f]:<{ancho}}", end=" ")
        for c in range(len(lista_paises)):
            print(f"{ventas[f][c]:<{ancho}}", end=" ")
        print()
    
def calcular_totales(ventas):
    totales = []
    
    for f in range(len(ventas)):
        suma = 0
        for c in range (len(ventas[f])):
            suma += ventas[f][c]
        totales.append(suma)
    
    return totales

def titulo_mas_vendido_total (ventas, lista_videojuegos):
    totales = calcular_totales(ventas)
    mayor = totales[0]
    for i in range (1,len(totales)):
        if totales [i] > mayor:
            mayor = totales[i]
    
    print("=== TÍTULO MÁS VENDIDO EN TOTAL ===")
    
    for i in range(len(totales)):
        if totales[i] == mayor:
            print(f"{lista_videojuegos[i]} - {mayor} unidades")

def titulo_mas_vendido_por_pais(ventas, lista_videojuegos, lista_paises):
    print()
    print("=== TÍTULO MÁS VENDIDO POR PAÍS ===")
    print()
    for c in range(len(lista_paises)):
        mayor = ventas[0][c]
        for f in range(1, len(ventas)):
            if ventas[f][c] > mayor:
                mayor = ventas[f][c]
        print()
        print(f"País: {lista_paises[c]}")
        print()
        for f in range(len(ventas)):
            if ventas [f][c] == mayor:
                print(f"{lista_videojuegos[f]} - {mayor} unidades")

def pais_menor_ventas_titulo(ventas, lista_videojuegos, lista_paises):
    print("=== PAÍS CON MENOS VENTAS POR TÍTULO ===")
    
    for f in range(len(ventas)):
        menor = ventas[f][0]
        for c in range(1, len(ventas[f])):
            if ventas [f][c] < menor:
                menor = ventas [f][c]
        print()
        print(f"Videojuego: {lista_videojuegos[f]}")
        
        for c in range(len(ventas[f])):
            if ventas[f][c] == menor:
                print(f"{lista_paises[c]} - {menor} unidades")

def mostrar_ranking(ventas, lista_videojuegos):
    totales = calcular_totales(ventas)
    nombres = []
    
    for i in range(len(lista_videojuegos)):
        nombres.append(lista_videojuegos[i])
    
    for i in range(len(totales) - 1):
        for j in range(len(totales) - 1 - i):
            if totales[j] < totales [j + 1]:
                aux = totales[j]
                totales[j] = totales[j + 1]
                totales[j + 1] = aux
                
                aux = nombres[j]
                nombres[j] = nombres[j + 1]
                nombres[j + 1] = aux
    print()        
    print("=== RANKING DE VIDEOJUEGOS ===")
    print("Método utilizado: ORDENAMIENTO BURBUJA")
    print()
    
    for i in range(len(totales)):
        print(f"{i + 1}. {nombres[i]} - {totales[i]} unidades")

def buscar_titulo(nombre, lista_videojuegos):
    posicion = -1
    for i in range(len(lista_videojuegos)):
        if lista_videojuegos[i] == nombre:
            posicion = i
    return posicion

def consultar_ventas(ventas, lista_videojuegos, lista_paises):
    
    print("========================================")
    print("CONSULTAR VENTAS DE UN TITULO EN UN PAIS")
    print("========================================")

    nombre_juego = input("Ingrese el nombre del videojuego: ")

    fila = buscar_titulo(nombre_juego, lista_videojuegos)

    if fila == -1:
        print("El videojuego no existe")

    else:
        print()
        print("PAÍSES DISPONIBLES:")
        print()
        
        for c in range(len(lista_paises)):
            print(f"{c + 1} . {lista_paises[c]}")
        print()
        numero_pais = int(input("Seleccione el número del país: "))

        while numero_pais < 1 or numero_pais > len(lista_paises):
            print("País incorrecto, intenta nuevamente.")
            numero_pais = int(input("Ingrese el numero del país: "))

        columna = numero_pais - 1
        print()
        print("==========================================")
        print("           VENTAS ENCONTRADAS             ")
        print("==========================================")
        print()
        
        print(f"Videojuego: {lista_videojuegos[fila]}")
        print(f"País: {lista_paises[columna]}")
        print(f"Unidades vendidas: {ventas[fila][columna]}")
        
def intercambiar_ventas(ventas, lista_videojuegos, lista_paises):

    print("========================================")
    print("       INTERCAMBIO DE VENTAS")
    print("========================================")
    print()
    print("VIDEOJUEGOS DISPONIBLES:")
    print()
    for i in range(len(lista_videojuegos)):
        print(f"{i + 1}.{lista_videojuegos[i]}")
    print()
    print("PAÍSES DISPONIBLES:")
    print()
    for c in range(len(lista_paises)):
        print(f"{c + 1}.{lista_paises[c]}")
    print()
    videojuego1 = int(input("Seleccione el primer videojuego: "))

    videojuego2 = int(input("Seleccione el segundo videojuego: "))

    pais = int(input("Seleccione el país: ")) 
    
    while videojuego1 < 1 or videojuego1 > len(lista_videojuegos):
        print("Videojuego incorrecto, intenta nuevamente.")
        videojuego1 = int(input("Seleccione el primer videojuego: "))


    while videojuego2 < 1 or videojuego2 > len(lista_videojuegos) or videojuego2 == videojuego1:
        print("Seleccione un videojuego válido o diferente al primero.")
        videojuego2 = int(input("Seleccione el segundo videojuego: "))
        
    while pais < 1 or pais > len(lista_paises):
        print("País incorrecto, intenta nuevamente.")
        pais = int(input("Seleccione el pais: "))
        
    fila1 = videojuego1 - 1
    fila2 = videojuego2 - 1
    columna = pais - 1
    
    aux = ventas[fila1][columna]

    ventas[fila1][columna] = ventas[fila2][columna]

    ventas[fila2][columna] = aux
    print()
    print("INTERCAMBIO REALIZADO CORRECTAMENTE")
    print()
    print(f"{lista_videojuegos[fila1]}: {ventas[fila1][columna]} unidades")
    print()
    print(f"{lista_videojuegos[fila2]}: {ventas[fila2][columna]} unidades")

def acumulado_recursivo(fila, posicion):
    if posicion == len(fila):
        return 0
    
    return fila[posicion] + acumulado_recursivo(fila, posicion + 1)

def total_general_recursivo(ventas, posicion):
    if posicion == len(ventas):
        return 0
    
    return acumulado_recursivo(ventas[posicion], 0) + total_general_recursivo(ventas, posicion + 1)
    
def reporte_recursivo(ventas, ventas_originales, lista_videojuegos):
   
   print("========================================")
   print("       REPORTE RECURSIVO DE VENTAS")
   print("========================================")

   print()
   print("COMPARACIÓN DE TOTALES POR VIDEOJUEGO")
   print()

   for i in range(len(ventas)):

       total_original = acumulado_recursivo(ventas_originales[i], 0)

       total_actual = acumulado_recursivo(ventas[i], 0)

       print(f"Videojuego: {lista_videojuegos[i]}")
       print(f"Total original: {total_original} unidades")
       print(f"Total actual:   {total_actual} unidades")

       if total_original != total_actual:
           print("Estado: EL TOTAL SE HA MODIFICADO")
       else:
           print("Estado: EL TOTAL NO PRESENTA CAMBIOS")

       print("----------------------------------------")

   total_original_general = total_general_recursivo(ventas_originales, 0)

   total_actual_general = total_general_recursivo(ventas, 0)

   print()
   print("========================================")
   print("          COMPROBACIÓN GENERAL")
   print("========================================")
   print()

   print(f"Total general original: {total_original_general}")
   print(f"Total general actual:   {total_actual_general}")

   if total_original_general == total_actual_general:
       print()
       print("VERIFICACIÓN CORRECTA")
       print("El intercambio no perdió ni duplicó registros.")
   else:
       print()
       print("ADVERTENCIA: Los totales generales son diferentes.")


def mostrar_menu ():
    print("========================================")
    print("     SISTEMA DE MONITOREO DE VENTAS     ")
    print("========================================")
    print()
    print("1. Mostrar matriz de ventas")
    print("2. Título más vendido en total")
    print("3. Título más vendido por país")
    print("4. País con menos ventas por título")
    print("5. Ranking de títulos (método: Burbuja)")
    print("6. Consultar ventas de un título en un país")
    print("7. Intercambiar ventas de dos títulos en un país")
    print("8. Verificación recursiva de los totales")
    print("9. Salir")
    print()
    
    opcion = int(input("Elija una opción (1 - 9): "))
    
    return opcion

def main():
    print("----------------------------------------")
    print("      CAPACIDAD MÁXIMA DEL SISTEMA      ")
    print("----------------------------------------")
    print(f"Videojuegos: {max_videojuegos}")
    print(f"Países: {max_paises}")
    
    videojuegos = int(input("Ingrese la cantidad de videojuegos: "))
    paises = int(input("Ingrese la cantidad de países: "))
    
    videojuegos, paises = cantidad_min_max(videojuegos, paises)
    
    print("Configuración completada.")
    print(f"Videojuegos registrados: {videojuegos}")
    print(f"Países registrados: {paises}")
    
    lista_videojuegos = crear_videojuegos(videojuegos)

    lista_paises = crear_paises(paises)

    ventas = generar_ventas(videojuegos, paises)
    
    #GUARDAR LA MATRIZ ORIGINAL ANTES DE CUALQUIER INTERCAMBIO
    ventas_originales = copiar_matriz(ventas)
    
    print("VIDEOJUEGOS REGISTRADOS:")
    print(lista_videojuegos)
    print("PAÍSES REGISTRADOS:")
    print(lista_paises)
    
    print(" ")
    
    #MENU PRINCIPAL
    opcion = 0
    
    while opcion != 9:
        opcion = mostrar_menu()
        
        if opcion == 1:
            mostrar_ventas(ventas, lista_videojuegos, lista_paises)
            print(" ")
        elif opcion == 2:
            titulo_mas_vendido_total(ventas, lista_videojuegos)
            print(" ")

        elif opcion == 3:
            titulo_mas_vendido_por_pais(ventas, lista_videojuegos, lista_paises)
            print(" ")

        elif opcion == 4: 
            pais_menor_ventas_titulo(ventas, lista_videojuegos, lista_paises)
            print(" ")

        elif opcion == 5: 
            mostrar_ranking(ventas, lista_videojuegos)
            print(" ")

        elif opcion == 6:
            consultar_ventas(ventas, lista_videojuegos, lista_paises)
            print(" ")

        elif opcion == 7: 
            intercambiar_ventas(ventas, lista_videojuegos, lista_paises)
            print(" ")

        elif opcion == 8:
            reporte_recursivo(ventas, ventas_originales,lista_videojuegos)
            print(" ")

        elif opcion == 9:
            print("SE CERRÓ EL PROGRAMA CORRECTAMENTE")
            print(" ")

        else:
            print("Opción incorrecta. Seleccione entre 1 y 9")
            print(" ")

main()
