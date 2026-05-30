def marcar_completada(lista_tareas, posicion):
    """
    Modifica el estado de una tarea específica a True (Completada).
    Cuenta con manejo de excepciones en caso de que el índice proporcionado 
    esté fuera del rango de la lista.
    Recibe como argumentos: lista_tareas (list): Lista que contiene la tarea a modificar.
                            posicion (int): Índice de la tarea en la lista.
    """
    try:
        lista_tareas[posicion]["completada"] = True
        print(">> Tarea completada")
    except IndexError:
        print(">> ¡Error, posición invalida!")