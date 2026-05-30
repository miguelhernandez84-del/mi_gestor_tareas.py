def mostrar_menu():
    """
    Muestra la interfaz del menú en la consola y captura la opción del usuario.
    Controla errores en caso de que el usuario ingrese texto en lugar de un número.
    Retorna una variable de tipo int con La opción seleccionada por el usuario, o 0 si la entrada fue inválida.
    """
    print("""
            ****************************************
                              MENÚ
            ****************************************
            1. Ver tareas
            2. Agregar tarea
            3. Marcar tarea completada
            4. Mostrar total de tareas pendientes
            5. Salir
            ****************************************
            """)
    
    try:
        opcion = int(input("<< Seleccione una opción: "))
        return opcion
    except ValueError:
        print(">> ¡Error, No ingreso un número!")
        return 0