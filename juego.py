#Importamos random que nos permite utilizar una funcion de azar
import random

#Iniciamos la clase juego donde va contener todas las funciones que se utilizaran en el otro archivo
class Juego:
    def __init__(self):
        #Al iniciar el juego se crea un nuevo mazo
        self.mazo = self.crear_mazo()

    #Esta funcion crea el mazo con los nombres y valores de las cartas
    def crear_mazo(self):
        #Todas las cartas desde el As hasta K
        nombres = {
            1: "As",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
            11: "J",
            12: "Q",
            13: "K"
        }

        #Indicamos el valor especial de las cartas, ya que la J,Q y K valen 10 puntos
        valores = {
            1: 11,
            11: 10,
            12: 10,
            13: 10
        }

        #Lista vacia donde se guardaran los valores de las cartas
        mazo = []
        #Recorremos todas las cartas para crearlas
        for n in range(1, 14):
            carta = {
                #Obtiene el nombre de la carta
                "nombre": nombres[n],
                #Revisa si la carta tiene algún valor especial como J o As
                #Si tiene valor especial devuelve ese valor
                #De lo contrario se queda con el valor que tenga n
                #Si esta en 5, el valor que devuelve es 5
                "valor": valores.get(n, n)
            }
            #Con la funcion append añade la carta a mazo
            mazo.append(carta)
        return mazo
    
    #Crea dos cartas nuevas para añadirlas al mazo
    def mano_nueva(self):
        carta1 = random.choice(self.mazo) #Primera carta al azar
        carta2 = random.choice(self.mazo) #Segunda carta al azar
        #Se devuelve un diccionario con la informacion de la mano del jugador
        #Por defecto seria un tamaña de dos cartas
        #Y el valor de las cartas que hayan salido
        return {
            "tam": 2,
            "carta1": carta1,
            "carta2": carta2
        }

    #Añadimos una funcion que nos permita añadir mas cartas a la mano de un jugador si desea
    def agregar_carta(self, mano):
        nueva = random.choice(self.mazo)
        #Se aumenta el tamaño de la mano
        mano["tam"] += 1
        #Se guarda el numero de la carta, si se añado la tercera carta se guarda como carta3
        mano[f"carta{mano['tam']}"] = nueva
        return nueva

    #Se inicia la funcion de contar el valor de las cartas de un mazo
    def contar_puntos_mano(self, mano):
        #Se inicia 2 variables desde cero
        puntos = 0
        ases = 0

        #Se recorren todas las cartas, recorre desde 2 cartas hasta la cantidad que tenga el mazo
        for i in range(1, mano["tam"] + 1):
            carta = mano[f"carta{i}"]
            #Añade el valor de cada carta a la variable puntos
            puntos += carta["valor"]
            #Si una carta es un As suma uno a la variable ases
            #Esto se hace ya que un As puede valer 11 como 1
            if carta["nombre"] == "As":
                ases += 1

        #Acá revisa que si el jugador se paso del limite que es 21
        #Y tiene un As, valga 1
        #Esto se hace restando 10, porque anteriormente se conto As como 11
        #Entonces resta 10: 11-10=1
        #Y resta 1 para que no se repita infinitamente
        while puntos > 21 and ases > 0:
            puntos -= 10
            ases -= 1

        return puntos

    #La casa debe pedir una carta si tiene menos de 17 puntos
    def casa_debe_continuar(self, mano_casa):
        puntos = self.contar_puntos_mano(mano_casa)
        return puntos < 17
