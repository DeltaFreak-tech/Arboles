from nodo import Nodo


class Arbol:
    # creación del arbol
    def crea_arbol(self, apnodo):
        print("Existe nodo izquierdo en " + apnodo.info + " SI=s, NO=n")
        res = input()[0]
        if res == "s":
            print("Introduce el valor del nodo del arbol")
            otro = Nodo(input()[0])
            apnodo.izq = (
                otro  # enlaza el nodo actual por la izquierda al nuevo nodo (otro)
            )
            self.crea_arbol(
                apnodo.izq
            )  # llamada recursiva a crea arbol para crear otro nodo izquierdo
        else:
            apnodo.izq = (
                None  # si ya no hay más nodos izquierda apunta a None el último
            )

        print("Existe nodo derecho en " + apnodo.info + " SI=s, NO=n")
        res = input()[0]
        if res == "s":
            print("Introduce el valor del nodo del arbol")
            otro = Nodo(input()[0])
            apnodo.der = (
                otro  # enlaza el nodo actual por la derecha al nuevo nodo (otro)
            )
            self.crea_arbol(apnodo.der)  # llamada recursiva con derecha
        else:
            apnodo.der = (
                None  # si ya no hay más nodos por derecha apunta a None el último
            )

    def preorden(self, apnodo):
        if apnodo is not None:
            print(apnodo.info, end=" ")
            self.preorden(apnodo.izq)
            self.preorden(apnodo.der)

    def inorden(self, apnodo):
        if apnodo is not None:
            self.inorden(apnodo.izq)
            print(apnodo.info, end=" ")
            self.inorden(apnodo.der)

    def posorden(self, apnodo):
        if apnodo is not None:
            self.posorden(apnodo.izq)
            self.posorden(apnodo.der)
            print(apnodo.info, end=" ")

    # 5. Buscar un elemento en el árbol
    def buscar(self, apnodo, dato):
        if apnodo is None:
            return False
        if apnodo.info == dato:
            return True
        return self.buscar(apnodo.izq, dato) or self.buscar(apnodo.der, dato)

    # 6. Contar elementos del árbol
    def contar(self, apnodo):
        if apnodo is None:
            return 0
        return 1 + self.contar(apnodo.izq) + self.contar(apnodo.der)

    # 7. Ejercicio personal: Mostrar los nodos hoja (los que no tienen hijos)
    def mostrar_hojas(self, apnodo):
        if apnodo is not None:
            if apnodo.izq is None and apnodo.der is None:
                print(apnodo.info, end=" ")
            self.mostrar_hojas(apnodo.izq)
            self.mostrar_hojas(apnodo.der)
