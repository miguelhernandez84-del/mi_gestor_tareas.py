def mostrar_tareas(lista_tareas):
    """
    Imprime en consola el listado completo de tareas con su respectivo estado.
    Muestra '[ ]' si la tarea está pendiente y '[X]' si ya fue realizada.
    Recibe como argumento la lista de tareas.
    """
    item = 0
    print("----- LISTADO DE TAREAS -----")
    for tarea in lista_tareas:
        if (tarea["completada"] == False):
            item += 1
            print(f"{item}. {tarea['descripcion']} \t[ ]")
        else:
            item += 1
            print(f"{item}. {tarea['descripcion']} \t[X]")