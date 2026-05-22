lista_tareas = []
pendientes = 0

def obtener_tareas():
    continuar = 's'
    while(continuar != 'n'):
        
        if (continuar == 's' or continuar == 'n'):
            completada = False
            descripcion = input("<< Ingrese tarea pendiente: ")
            lista_tareas.append({"descripcion": descripcion, "completada": completada})
            continuar = input("<< ¿Desea agregar otra tarea S/N?: ").lower()
        else:
            print(">> ¡Error, digite un valor correcto!")
            continuar = input("<< ¿Desea agregar otra tarea S/N?: ").lower()

    return lista_tareas

def mostrar_tareas(lista_tareas):
    item = 0
    print("----- LISTADO DE TAREAS -----")
    for tarea in lista_tareas:
        if (lista_tareas[item]["completada"] == False):
            item += 1
            print(f"{item}. {lista_tareas[item-1]["descripcion"]} \t[]")
        else:
            item += 1
            print(f"{item}. {lista_tareas[item-1]["descripcion"]} \t[X]")

def agregar_tarea(lista_tareas, descripcion):
    completada = False
    lista_tareas.append({"descripcion": descripcion, "completada": completada})
    return lista_tareas

def marcar_completada(lista_tareas, posicion):
    try:
        lista_tareas[posicion]["completada"] = True
        print(">> Tarea completada")
    except IndexError:
        print(">> ¡Error, posición invalida!")

def contar_tareas_pendientes(lista_tareas, indice):
    global pendientes
    if indice == len(lista_tareas):
        pendientes = 0
    else:
        if lista_tareas[indice]["completada"] == False:
            indice += 1
            contar_tareas_pendientes(lista_tareas, indice)
            pendientes += 1
        else:
            indice += 1
            contar_tareas_pendientes(lista_tareas, indice)
        
    return pendientes

def funcionSeleccionada(opcion):
    
    match opcion:
        case 1:
            mostrar_tareas(lista_tareas)
            inicio()
        case 2:
            descripcion = input("<< Ingrese tarea nueva: ")
            agregar_tarea(lista_tareas, descripcion)
            inicio()
        case 3:
            posicion = int(input("<< Por favor ingrese la posición a modificar: ")) - 1 
            marcar_completada(lista_tareas, posicion)
            inicio()
        case 4:
            pendientes = contar_tareas_pendientes(lista_tareas, indice = 0)
            print(f">> Tiene {pendientes} tareas pendientes")
            inicio()
        case 5:
            print(">> Hasta luego...")
        case _:
            print(">> Por favor seleccione una opción valida.")
            inicio()

def mostrarMenu():
    opcion = 1
    while (opcion != 5):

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
            break
        except ValueError:
            print(">> ¡Error, No ingreso un número!")
    return opcion

def inicio():
    opcion = mostrarMenu()
    funcionSeleccionada(opcion)
    
lista_tareas = obtener_tareas()
inicio()