def agregar_tarea(lista_tareas, descripcion):
    """
    Añade una nueva tarea a la lista con el estado inicial de "pendiente" (False).
    Recibe como argumentos: lista_tareas (list): Lista donde se guardará la tarea.
                            descripcion (str): El texto explicativo de la tarea.
    Retorna la lista actualizada con la nueva tarea incluida.
    """
    completada = False
    lista_tareas.append({"descripcion": descripcion, "completada": completada})
    print("Tarea agregada exitosamente")
    return lista_tareas