import menu
import inicializacion_lista
import seleccion_menu


lista_tareas = []

def inicio():
    """
    Función principal que controla el bucle de ejecución del programa.
    Mantiene el menú activo hasta que el usuario decida salir con la opción 5.
    """
    opcion = 0
    while (opcion != 5):
        opcion = menu.mostrar_menu()
        seleccion_menu.ejecutar_opcion(lista_tareas, opcion)  
    

# --- Flujo Principal del Programa ---
lista_tareas = inicializacion_lista.obtener_tareas(lista_tareas) # Carga inicial de tareas
inicio() # Arranque del ciclo del menú
