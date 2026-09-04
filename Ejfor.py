import os
def VentaSuper():
    os.system("cls")
    VentaTotal = 0

    """Registra las ventas de lunes a domingo. 
    Calcula el total semanal y el promedio diario.
    """

    print("------------------------------------")
    print("     REGISTRO SEMANAL DE VENTAS     ")
    print("------------------------------------")

    for i in range (1, 8):
        try: contador = float(input(f"Venta total del día {i}: "))
        except: print("Error: Parámetros no válidos")
        VentaTotal += contador

    promediosemanal = VentaTotal / 7

    print(f"Total semanal = {VentaTotal}")
    print(f"Promedio semanal = {promediosemanal:2f}")
    print("------------------------------------")
    os.system("pause")

def RecepcionCafe():
    """
    Una cooperativa recibe 5 sacos. 
    Solicita el peso de cada uno, muestra su número de recepción 
    y calcula el peso total.
    """
    
    os.system("cls")
    print("------------------------------------")
    print("     RECEPCIÓN DE SACOS DE CAFÉ     ")
    print("------------------------------------")

    pesoTotal = 0

    for i in range(1, 6):
        try: peso = float(input(f"Peso del saco {i}: "))
        except: print("Error: Parámetros no válidos")
        pesoTotal += peso
        print(f"Saco {i} recibido con éxito")

    print(f"Peso total de los sacos = {pesoTotal}")
    print("------------------------------------")
    os.system("pause")

def RevisionInventario():
    """
    Una distribuidora revisa 8 productos. Solicita nombre y existencia; 
    muestra los que tienen menos de 10 unidades y cuenta las alertas.
    """
        
    os.system("cls")
    print("------------------------------------")
    print("       REVISIÓN DE INVENTARIO       ")
    print("------------------------------------")

    alertas = 0

    for i in range(1, 9):
        nombre = input(f"Nombre del producto {i}: ")
        try: existencia = int(input(f"Existencia del producto {i}: "))
        except: print("Error: Parámetros no válidos")
        if existencia < 10:
            print(f"Alerta: Producto {nombre} con existencia baja ({existencia})")
            alertas += 1

        print(f"Total de alertas: {alertas}")
        print("------------------------------------")
        os.system("pause")

def ProduccionPan():
    """Una panadería registra durante 
    6 días la producción y las ventas.
    Calcula totales y producto sobrante.sumary_line
    """

    os.system("cls")
    print("------------------------------------")
    print("   REGISTRO DE PRODUCCIÓN Y VENTA   ")
    print("------------------------------------")

    produccionTotal = 0
    ventaTotal = 0

    for i in range(1, 7):
        try: produccion = int(input(f"Producción del día {i}: "))
        except: print("Error: Parámetros no válidos")
        try: venta = int(input(f"Venta del día {i}: "))
        except: print("Error: Parámetros no válidos")
        produccionTotal += produccion
        ventaTotal += venta

    sobrante = produccionTotal - ventaTotal

    print(f"Producción total = {produccionTotal}")
    print(f"Venta total = {ventaTotal}")
    print(f"Producto sobrante = {sobrante}")
    print("------------------------------------")
    os.system("pause")

def EvaluacionServicio():
    """Un restaurante recoge 10 calificaciones entre 1 y 5. 
    Calcula el promedio y cuenta cuántas fueron 4 o 5."""

    os.system("cls")
    print("------------------------------------")
    print("     EVALUACIÓN DE SERVICIO         ")
    print("------------------------------------")

    calificaciones = []
    buenas = 0

    for i in range(1, 11):
        try: calificacion = int(input(f"Calificación {i} (1-5): "))
        except: print("Error: Parámetros no válidos")
        if calificacion < 1 or calificacion > 5:
            print("Error: Calificación fuera de rango")
            continue
        
        if calificacion >= 4:
            buenas += 1

    promedio = sum(calificaciones) / 10

    print(f"Promedio de calificaciones = {promedio:.2f}")
    print(f"Cantidad de calificaciones buenas (4 o 5) = {buenas}")
    print("------------------------------------")
    os.system("pause")