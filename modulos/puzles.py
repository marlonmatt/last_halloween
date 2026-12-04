def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """
    suma las horas en un reloj de 12 horas y te devuelve la hora final
    """
    hora_final = hora_actual - 1 + horas_a_sumar
    hora_final = hora_final % 12
    hora_final = hora_final + 1
    return hora_final


def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    """
    cuenta los dígitos acertados y los que están en el codigo secreto pero en otro sitio y los retorna
    """
    aciertos_posicion = 0
    aciertos_fuera_posicion = 0
    intento_sobrante = []
    secreto_sobrante = []

    if len(intento) == len(codigo_secreto):
        for posicion in range(len(intento)):
            if intento[posicion] == codigo_secreto[posicion]:
                aciertos_posicion += 1
            else:
                intento_sobrante.append(intento[posicion])
                secreto_sobrante.append(codigo_secreto[posicion])

        for digito in intento_sobrante:
            if digito in secreto_sobrante:
                aciertos_fuera_posicion += 1
                secreto_sobrante.remove(digito)

    return (aciertos_posicion, aciertos_fuera_posicion)


def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """
    compara el intento con el código secreto y te da una pista
    """
    if codigo_secreto == intento:
        resultado = "EXACTO"
    elif codigo_secreto > intento:
        diferencia = codigo_secreto - intento
        if diferencia <= 15:
            resultado = "ARDIENDO_MAYOR"
        else:
            resultado = "FRIO_MAYOR"
    else:
        diferencia = intento - codigo_secreto

        if diferencia <= 15:
            resultado = "ARDIENDO_MENOR"
        else:
            resultado = "FRIO_MENOR"

    return resultado


def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """
    compara las palabras sin importar las mayúsculas o espacios y  dice si coinciden
    """
    intento_limpio = intento.strip().lower()
    solucion_limpia = solucion.strip().lower()

    if intento_limpio == solucion_limpia:
        resultado = True
    else:
        resultado = False

    return resultado


def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """
    mira si elegiste una opción segura y te dice el resultado
    """
    opcion = opcion_elegida.lower()

    if opcion in opciones_seguras:
        resultado = True
    else:
        resultado = False

    return resultado
