import os
from unittest import case

from Ejfor import VentaSuper, RecepcionCafe, RevisionInventario, ProduccionPan, EvaluacionServicio
from Ejwhile import CierreCaja, AccesoSistema, CantidadPedido, Combustible, Reposicion
def main():
    os.system("cls")
    print("------------------------------------")
    print("                MENÚ                ")
    print("------------------------------------")
    print("1. For")
    print("2. While")
    opcion = int(input("Seleccione una opción: "))
    print("------------------------------------")

    while opcion != 2:
        match opcion:
            case 1:
                os.system("cls")

                print("------------------------------------")
                print("             MENÚ DE FOR            ")
                print("------------------------------------")
                print("1. Venta de súper")
                print("2. Recepción de café")
                print("3. Revisión de inventario")
                print("4. Producción de pan")
                print("5. Evaluación de servicio")
                opfor = int(input("Seleccione una opción: "))
                print("------------------------------------")

                while opfor != 5:
                    match opfor:
                        case 1:
                            VentaSuper()
                        case 2:
                            RecepcionCafe()
                        case 3:
                            RevisionInventario()
                        case 4:
                            ProduccionPan()
                        case 5:
                            EvaluacionServicio()
                        case _:
                            print("Opción no válida")
                        
            case 2:
                os.system("cls")
                print("------------------------------------")
                print("            MENÚ DE WHILE           ")
                print("------------------------------------")
                print("1. Cierre de caja")
                print("2. Acceso al sistema")
                print("3. Cantidad de pedido")
                print("4. Consumo de combustible")
                print("5. Reposición de existencias")
                opwhile = int(input("Seleccione una opción:"))
                print("------------------------------------")

                while opwhile != 5:

                    match opwhile:
                        case 1:
                            CierreCaja()
                        case 2:
                            AccesoSistema()
                        case 3:
                            CantidadPedido()
                        case 4:
                            Combustible()
                        case 5:
                            Reposicion()
                        case _:
                            print("Error: Opción no válida")

            case _:
                print("Opción no válida")
            
main()