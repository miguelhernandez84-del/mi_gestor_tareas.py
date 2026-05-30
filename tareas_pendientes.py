def contar_tareas_pendientes(lista_tareas, indice = 0):
    """
    Cuenta de forma recursiva cuántas tareas tienen el estado 'completada' en False.
    Recibe como argumentos: lista_tareas (list): Lista de tareas a evaluar.
                            indice (int, opcional): Posición actual de la evaluación en la recursión. Por defecto es 0.
    Retorna un valor de tipo int con la cantidad total de tareas que quedan pendientes.
    """
    # CASO BASE
    if (indice == len(lista_tareas)):
        return 0

    # CASO RECURSIVO
    if (lista_tareas[indice]["completada"] == False):
        pendientes = 1
    else:
        pendientes = 0
        
    return pendientes + contar_tareas_pendientes(lista_tareas, indice + 1)