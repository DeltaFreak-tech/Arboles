from nodo import Nodo
from arbol import Arbol


def main():
    arbol = Arbol()
    raiz = None
    arbolCreado = False
    opcion = -1

    while True:
        print("==================================================")
        print("            IMPLEMENTACIÓN DE ÁRBOLES")
        print("==================================================")
        print("1. Crear árbol")
        print("2. Recorrido en Preorden")
        print("3. Recorrido en Inorden")
        print("4. Recorrido en Posorden")
        print("5. Buscar un elemento en el árbol")
        print("6. Contar elementos del árbol")
        print("7. Ejercicio personal (Mostrar nodos hoja)")
        print("0. Salir")
        print("==================================================")
        print("Seleccione una opción: ", end="")

        try:
            opcion = int(input())
            print()

            match opcion:
                case 1:
                    print("CREACIÓN DEL ÁRBOL")
                    print("==================")
                    print("Introduce el valor del nodo del arbol")
                    raiz = Nodo(input()[0])
                    arbol.crea_arbol(raiz)
                    arbolCreado = True
                    print("¡Árbol creado exitosamente!")

                case 2:
                    if not arbolCreado:
                        print("ERROR: Primero debe crear el árbol (Opción 1)")
                    else:
                        print("RECORRIDO EN PREORDEN")
                        print("=====================")
                        print("Resultado: ", end="")
                        arbol.preorden(raiz)
                        print()

                case 3:
                    if not arbolCreado:
                        print("ERROR: Primero debe crear el árbol (Opción 1)")
                    else:
                        print("RECORRIDO EN INORDEN")
                        print("====================")
                        print("Resultado: ", end="")
                        arbol.inorden(raiz)
                        print()

                case 4:
                    if not arbolCreado:
                        print("ERROR: Primero debe crear el árbol (Opción 1)")
                    else:
                        print("RECORRIDO EN POSORDEN")
                        print("=====================")
                        print("Resultado: ", end="")
                        arbol.posorden(raiz)
                        print()

                case 5:
                    if not arbolCreado:
                        print("Error: Primero debe crear el árbol (Opción 1)")
                    else:
                        print("BUSCAR ELEMENTO EN EL ÁRBOL")
                        print("============================")
                        print("Introduce el carácter a buscar: ", end="")
                        dato = input()[0]
                        if arbol.buscar(raiz, dato):
                            print(
                                f"Resultado: El elemento '{dato}' SÍ se encuentra en el árbol."
                            )
                        else:
                            print(
                                f"Resultado: El elemento '{dato}' NO está en el árbol."
                            )

                case 6:
                    if not arbolCreado:
                        print("ERROR: Primero debe crear el árbol (Opción 1)")
                    else:
                        print("CONTAR ELEMENTOS DEL ÁRBOL")
                        print("==========================")
                        total = arbol.contar(raiz)
                        print(f"Total de nodos en el árbol: {total}")

                case 7:
                    if not arbolCreado:
                        print("ERROR: Primero debe crear el árbol (Opción 1)")
                    else:
                        print("Los nodos hoja del árbol son: ", end="")
                        arbol.mostrar_hojas(raiz)
                        print()

                case 0:
                    print("¡Gracias por usar el programa!")
                    break

                case _:
                    print("Opción no válida. Intente nuevamente.")

        except ValueError:
            opcion = -1
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()
