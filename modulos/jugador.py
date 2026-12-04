def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """
    crea el personaje y te devuelve su ficha
    """
    arquetipos= {
        "detective": {
            "vida_max": 110, 
            "cordura_max": 90, 
            "inventario": ["linterna", "cuaderno"]
         },  
        "ocultista": {
            "vida_max": 85, 
            "cordura_max": 120, 
            "inventario": ["amuleto", "vela_negra"]  
        },
        "medico": {
            "vida_max": 100, 
            "cordura_max": 100, 
            "inventario": ["botiquin", "bisturi"]
        },
    }
    if arquetipo not in arquetipos:
        arquetipo="detective"

    personaje= {
        "nombre":nombre,
        "arquetipo": arquetipo,
        "vida": arquetipos[arquetipo]["vida_max"],
        "vida_max": arquetipos[arquetipo]["vida_max"],
        "cordura": arquetipos[arquetipo]["cordura_max"],
        "cordura_max":arquetipos[arquetipo]["cordura_max"],
        "estado_mental": calcular_estado_mental(
            arquetipos[arquetipo]["cordura_max"],
            arquetipos[arquetipo]["vida_max"],
        ),
        "inventario": arquetipos[arquetipo]["inventario"].copy(),
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual":"vestibulo",
    }
    return personaje

    

def calcular_estado_mental(cordura:int, vida:int)-> str:
    """
    calcula la vida y la cordura, y te dice el estado del personaje
    """
    if cordura<=0 or vida <=0:
        estado_mental= "CATATONICO"
    elif cordura <35  or (cordura <50  and vida <30):
        estado_mental= "PARANOICO"
    elif cordura <70 or vida< 45:
        estado_mental= "INQUIETO"
    else:
        estado_mental= "ESTABLE"

    return estado_mental


def modificar_vida(jugador: dict, cantidad: int) -> int:
    """
    suma y resta la vida sin pasarse de los límites y te devuelve la vida nueva
    """
    vida_nueva = jugador["vida"] + cantidad
    
    if vida_nueva < 0:
        vida_nueva = 0
    elif vida_nueva  > jugador["vida_max"]:
        vida_nueva= jugador["vida_max"]
    jugador["vida"] = vida_nueva
    jugador["estado_mental"] = calcular_estado_mental(
        jugador["cordura"], vida_nueva
    )
    return vida_nueva


def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    """
    modifica la cordura, actualiza el estado mental y te devuelve la cordura nueva
    """
    if cantidad < 0:
        if tiene_luz == True:
            cantidad=int(cantidad/2)

        if jugador["turno"] % 3 == 0:
            cantidad -=4

    cordura_nueva = jugador["cordura"] + cantidad

    if cordura_nueva > jugador["cordura_max"]:
        cordura_nueva = jugador["cordura_max"]
    elif cordura_nueva < 0:
        cordura_nueva = 0
    jugador["cordura"] = cordura_nueva
    jugador["estado_mental"] = calcular_estado_mental(
        cordura_nueva,
        jugador["vida"],
    )
    return cordura_nueva


def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    """
    añade el item si hay espacio y no está repetido y te dice si se añadio o no
    """
    tempo= False
    item= item.strip().lower()
    if item == "":
        item= False
    if len(jugador["inventario"]) >= limite or item in jugador["inventario"]:
        item= False
    if item != False:
        jugador["inventario"].append(item)
        tempo=True
    return tempo


def eliminar_item(jugador: dict, item: str) -> bool:
    """
    quita el item  y te dice si lo encontró o no en el inventario
    """
    tempo= False
    if item in jugador["inventario"]:
        jugador["inventario"].remove(item)
        tempo= True
    return tempo

    
def tiene_item(jugador: dict, item: str) -> bool:
    """
    busca el item en el inventario y te dice si está o no 
    """
    tempo=False
    if item.lower() in jugador["inventario"]:
        tempo= True

    return tempo


def usar_item(jugador: dict, item: str) -> str:
    """
    usa el item consumible y te da un mensaje con lo que pasó
    """
    item = item.strip().lower()
    mensaje = "este item no esta en inventario o no es consumible"

    if item in jugador["inventario"]:
        if item == "botiquin":
            modificar_vida(jugador, 35)
            eliminar_item(jugador, item)
            mensaje = "utilizaste el botiquin y recuperaste 35 de vida"
        elif item == "amuleto":
            modificar_cordura(jugador, 30)
            eliminar_item(jugador, item)
            mensaje = "utilizaste  el amuleto y recuperaste cordura."
        elif item == "vela_negra":
            modificar_cordura(jugador, 20)
            modificar_vida(jugador, 15)
            eliminar_item(jugador, item)
            mensaje = "utilizaste la vela negra y recuperaste vida y cordura."
        elif item == "tonico":
            modificar_vida(jugador, 20)
            modificar_cordura(jugador, 15)
            eliminar_item(jugador, item)
            mensaje = "utilizaste el tonico y recuperaste vida y cordura."

    return mensaje


def esta_vivo(jugador: dict) -> bool:
    """
    mira si el jugador tiene vida y cordura 
    """
    tempo = False
    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        tempo = True
    return tempo


def obtener_estado_formateado(jugador: dict) -> str:
    """
    hace un resumen del personaje y te lo devuelve
    """
    panel = "Nombre: " + jugador["nombre"] + "\n"
    panel += "Vida: " + str(jugador["vida"]) + "\n"
    panel += "Cordura: " + str(jugador["cordura"]) + "/" + str(jugador["cordura_max"]) + "\n"
    panel += "Estado mental: " + calcular_estado_mental (jugador["cordura"], jugador["vida"]) + "\n"
    panel += "Inventario: " + str(jugador["inventario"])
    return panel