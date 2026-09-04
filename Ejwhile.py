import os

def CierreCaja():
    """ Ingresa los montos de ventas hasta escribir 0. 
    Calcula el total recaudado y la cantidad de ventas.
    """

    os.system("cls")
    print("------------------------------------")
    print("           CIERRE DE CAJA           ")
    print("------------------------------------")

    totalRecaudado = 0
    cantidadVentas = 0

    while True:
        try: monto = float(input("Monto de la venta (0 para terminar): "))
        except: print("Error: Parámetros no válidos")
        if monto == 0:
            break
        totalRecaudado += monto
        cantidadVentas += 1

    print(f"Total recaudado: {totalRecaudado}")
    print(f"Cantidad de ventas: {cantidadVentas}")
    print("------------------------------------")
    os.system("pause")

def AccesoSistema():
    """Solicita la clave hasta que sea correcta. 
    Cuenta los intentos e informa cuántos fueron necesarios.
    """
    
    os.system("cls")
    print("------------------------------------")
    print("          ACCESO AL SISTEMA         ")
    print("------------------------------------")

    ClaveCorrecta = "1234"
    intentos = 0

    while True:
        claveIngresada = input("Ingrese la clave: ")

        intentos += 1

        if claveIngresada == ClaveCorrecta:
            print(f"Acceso concedido. Intentos: {intentos}")
            break
        else:
            print("Clave incorrecta. Intente nuevamente.")

def CantidadPedido():
    """Un distribuidor acepta de 1 a 100 unidades. 
    Solicita la cantidad hasta que sea válida y luego calcula el total.
    """
    
    os.system("cls")
    print("------------------------------------")
    print("        CANTIDAD DE PEDIDOS         ")
    print("------------------------------------")

    while True:
        try: cantidad = int(input("Ingrese la cantidad de unidades (1-100): "))
        except: print("Error: Parámetros no válidos")
        if 1 <= cantidad <= 100:
            break
        else:
            print("Cantidad inválida. Intente nuevamente.")

    precioUnitario = 10
    total = cantidad * precioUnitario

    print(f"Cantidad válida: {cantidad}")
    print(f"Total a pagar: {total}")
    print("------------------------------------")
    os.system("pause")

def Combustible():
    """Una motocicleta inicia con 8 litros. 
    Registra el consumo de cada recorrido mientras 
    quede combustible y alerta al llegar a 1 litro.
    """
    
    os.system("cls")
    print("------------------------------------")
    print("        CONSUMO DE COMBUSTIBLE      ")
    print("------------------------------------")

    combustible = 8

    while combustible > 0:
        try: consumo = float(input("Ingrese el consumo del recorrido (litros): "))
        except: print("Error: Parámetros no válidos")
        combustible -= consumo
        if combustible <= 1:
            print(f"Alerta: Combustible bajo ({combustible} litros restantes)")
        else:
            print(f"Combustible restante: {combustible} litros")

    print("Se ha quedado sin combustible.")
    print("------------------------------------")
    os.system("pause")

def Reposicion():
    """
    Una tienda tiene 3 unidades y desea llegar a 20. 
    Solicita cada reposición y termina al alcanzar o superar la meta.
    """

    os.system("cls")
    print("------------------------------------")
    print("     REPOSICIÓN DE EXISTENCIAS     ")
    print("------------------------------------")

    stock = 3
    meta = 20

    while stock < meta:
        try: reposicion = int(input(f"Stock actual: {stock}. Ingrese la cantidad a reponer: "))
        except: print("Error: Parámetros no válidos")
        stock += reposicion
        if stock >= meta:
            print(f"Meta alcanzada. Stock final: {stock}")
            break
        else:
            print(f"Stock actualizado: {stock}")

    print("------------------------------------")
    os.system("pause")