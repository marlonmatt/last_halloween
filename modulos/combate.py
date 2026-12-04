import random
from modulos import jugador as mod_jugador
from modulos import utils


def crear_monstruo(tipo: str) -> dict:
    """
    crea un monstruo del bestiario y te devuelve sus datos
    """
    bestiario = {
        "cuervo_sombrio": {
            "nombre": "cuervo_sombrio",
            "vida": 40,
            "ataque_min": 6,
            "ataque_max": 12,
            "debilidad": "linterna",
            "probabilidad_huida": 50,
        },
        "espectro": {
            "nombre": "espectro",
            "vida": 55,
            "ataque_min": 8,
            "ataque_max": 16,
            "debilidad": "vela_negra",
            "probabilidad_huida": 35,
        },
        "doctor_plaga": {
            "nombre": "doctor_plaga",
            "vida": 75,
            "ataque_min": 12,
            "ataque_max": 20,
            "debilidad": "amuleto",
            "probabilidad_huida": 20,
        },
        "dama_del_velo": {
            "nombre": "dama_del_velo",
            "vida": 95,
            "ataque_min": 15,
            "ataque_max": 25,
            "debilidad": "bisturi",
            "probabilidad_huida": 10,
        },
    }

    if tipo not in bestiario:
        tipo = "cuervo_sombrio"

    monstruo = bestiario[tipo].copy()
    return monstruo


def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """
    calcula el daño del jugador y te dice si fue crítico
    """
    dano = utils.tirar_dados(6, 2, valor_forzado=dados_manuales)
    es_critico = monstruo["debilidad"] in jugador["inventario"]

    if es_critico:
        dano += 10

    return dano, es_critico


def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """
    calcula cuánto daño hace el monstruo y te devuelve ese daño
    """
    if dado_manual is None:
        dano = random.randint(monstruo["ataque_min"], monstruo["ataque_max"])
    else:
        dano = dado_manual

    return dano


def resolver_turno_combate(jugador: dict,monstruo: dict,accion: str,objeto: str = "",tirada_huida: int = None,dano_jugador_manual: int = None,dano_monstruo_manual: int = None,) -> dict:
    """
    resuelve la acción del turno y te devuelve cómo quedó el combate
    """
    cordura_inicial = jugador["cordura"]
    resultado = {
        "huida_exitosa": False,
        "dano_monstruo_recibido": 0,
        "dano_jugador_recibido": 0,
        "cordura_cambio": 0,
        "monstruo_derrotado": monstruo["vida"] <= 0,
        "mensaje": "",
    }

    if accion == "huir":
        resultado["huida_exitosa"] = utils.comprobar_probabilidad(
            monstruo["probabilidad_huida"], valor_azar=tirada_huida
        )

        if resultado["huida_exitosa"]:
            resultado["mensaje"] = "escapaste del monstruo."
        else:
            dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            mod_jugador.modificar_vida(jugador, -dano)
            resultado["dano_monstruo_recibido"] = dano
            resultado["mensaje"] = "no pudiste escapar. El monstruo te ataca."

    elif accion == "atacar":
        resultado_dano = calcular_dano_jugador(
            jugador, monstruo, dano_jugador_manual
        )
        dano = resultado_dano[0]
        monstruo["vida"] -= dano
        resultado["dano_jugador_recibido"] = dano

        if monstruo["vida"] <= 0:
            resultado["mensaje"] = "derrotaste al monstruo."
        else:
            dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            mod_jugador.modificar_vida(jugador, -dano)
            resultado["dano_monstruo_recibido"] = dano
            resultado["mensaje"] = "El monstruo sigue con vida y te contraatacara ."

    elif accion == "calmarse":
        mod_jugador.modificar_cordura(jugador, 15)
        dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual) // 2
        mod_jugador.modificar_vida(jugador, -dano)
        resultado["dano_monstruo_recibido"] = dano
        resultado["mensaje"] = "Recuperaste cordura, pero el monstruo te ataca."

    elif accion == "usar_item":
        resultado["mensaje"] = mod_jugador.usar_item(jugador, objeto)
        dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        mod_jugador.modificar_vida(jugador, -dano)
        resultado["dano_monstruo_recibido"] = dano
        resultado["mensaje"] += " El monstruo te contraataca."

    resultado["cordura_cambio"] = jugador["cordura"] - cordura_inicial
    resultado["monstruo_derrotado"] = monstruo["vida"] <= 0
    return resultado


