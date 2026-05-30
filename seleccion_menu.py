import mi_gestor_tareas
import menu
import mostrar_tareas
import tarea_completada
import tareas_pendientes
import agregar_tarea
import inicializacion_lista
import seleccion_menu

def ejecutar_opcion(lista_tareas, opcion):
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
            tarea_completada.marcar_completada(lista_tareas, posicion)
        case 4:
            pendientes = tareas_pendientes.contar_tareas_pendientes(lista_tareas)
            print(f">> Tiene {pendientes} tareas pendientes")
        case 5:
            print(">> Hasta luego...")
        case _:
            print(">> Por favor seleccione una opción valida.")