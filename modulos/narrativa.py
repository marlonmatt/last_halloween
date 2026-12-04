from modulos import utils

def escena(jugador: dict) -> str:
    """
     muestra las salas, avanza el turno y devuelve a dónde vas
    """
    grafo_exploracion = {
        "vestibulo": ["biblioteca", "botica"],
        "biblioteca": ["vestibulo"],
        "botica": ["vestibulo", "sotano"],
        "sotano": ["capilla"],
        "capilla": ["sotano", "desvan_ritual", "vestibulo"],
        "desvan_ritual": ["capilla"],
    }   

    sala_actual = jugador["habitacion_actual"]
    destinos = grafo_exploracion[sala_actual]

    numero = 1
    for destino in destinos:
        print(f"{numero}, {destino}")
        numero += 1

    opcion = utils.leer_entero("Elige una sala: ",1,len(destinos),)
    jugador["turno"] += 1
    return destinos[opcion - 1]


def escena_vestibulo(jugador: dict) -> str:
    """
     deja elegir a dónde ir desde el vestíbulo y devuelve la sala elegida
    """
    return escena(jugador)


def escena_biblioteca(jugador: dict) -> str:
    """
     deja elegir a dónde ir desde la biblioteca y devuelve la sala elegida
    """
    return escena(jugador)


def escena_botica(jugador: dict) -> str:
    """
     deja elegir a dónde ir desde la botica y devuelve la sala elegida
    """
    return escena(jugador)


def escena_sotano(jugador: dict) -> str:
    """
     deja elegir a dónde ir desde el sótano y devuelve la sala elegida
    """
    return escena(jugador)


def escena_capilla(jugador: dict) -> str:
    """
     deja elegir a dónde ir desde la capilla y devuelve la sala elegida
    """
    return escena(jugador)


def escena_desvan_ritual(jugador: dict) -> str:
    """
     deja elegir a dónde ir desde el desván ritual y devuelve la sala elegida
    """
    return escena(jugador)


def determinar_final(jugador: dict,escapo_con_exito: bool,pacto_aceptado: bool = False,) -> tuple:
    """
    decide cómo termina la partida y te devuelve el final y su mensaje
    """
    estado_actual = ("atrapado_en_la_niebla", "No lograste escapar")

    if jugador["vida"] <= 0:
        estado_actual = ("colapso_fisico", "moriste")
    elif jugador["cordura"] <= 0:
        estado_actual = ("locura_eterna", "perdiste la cordura")
    elif pacto_aceptado:
        estado_actual = ("pacto_sombrio", "aceptaste el pacto")
    elif escapo_con_exito and jugador["reliquias"] >= 2 and jugador["vida"] >= 50 and jugador["cordura"] >= 50:
        estado_actual = ("victoria_legendaria", "escapaste con varias reliquias y en buen estado")
    elif escapo_con_exito and jugador["reliquias"] >= 1 and (jugador["vida"] < 50 or jugador["cordura"] < 50):
        estado_actual = ("victoria_agonica", "escapaste, pero debilitado")
    elif escapo_con_exito and jugador["reliquias"] == 0:
        estado_actual = ("huida_cobarde", "escapaste sin reliquias")

    return estado_actual
