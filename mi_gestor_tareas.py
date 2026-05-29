lista_tareas = []

def obtener_tareas():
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

def ejecutar_opcion(opcion):
    """
    Evalúa la opción seleccionada en el menú y ejecuta la acción correspondiente.
    Recibe como argumento la opcion (int): Número de la opción elegida por el usuario.
    """
    match opcion:
        case 1:
            mostrar_tareas(lista_tareas)
        case 2:
            descripcion = input("<< Ingrese tarea nueva: ")
            agregar_tarea(lista_tareas, descripcion)
        case 3:
            posicion = int(input("<< Por favor ingrese la posición a modificar: ")) - 1 
            marcar_completada(lista_tareas, posicion)
        case 4:
            pendientes = contar_tareas_pendientes(lista_tareas)
            print(f">> Tiene {pendientes} tareas pendientes")
        case 5:
            print(">> Hasta luego...")
        case _:
            print(">> Por favor seleccione una opción valida.")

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
    

def inicio():
    """
    Función principal que controla el bucle de ejecución del programa.
    Mantiene el menú activo hasta que el usuario decida salir con la opción 5.
    """
    opcion = 0
    while (opcion != 5):
        opcion = mostrar_menu()
        ejecutar_opcion(opcion)  
    

# --- Flujo Principal del Programa ---
lista_tareas = obtener_tareas() # Carga inicial de tareas
inicio()                        # Arranque del ciclo del menú
