def obtener_tareas(lista_tareas):
    """
    Solicita al usuario tareas de forma interactiva y las almacena al iniciar el programa.
    Controla el flujo mediante un ciclo 'while' que valida la entrada del usuario 
    para continuar ('s') o detenerse ('n').
    Retorna la lista de empleados.
    """
    continuar = 's'
    while (continuar != 'n'):
        
        if (continuar == 's'):
            completada = False
            descripcion = input("<< Ingrese tarea pendiente: ")
            lista_tareas.append({"descripcion": descripcion, "completada": completada})
            continuar = input("<< ¿Desea agregar otra tarea S/N?: ").lower()
        else:
            print(">> ¡Error, digite un valor correcto!")
            continuar = input("<< ¿Desea agregar otra tarea S/N?: ").lower()

    return lista_tareas