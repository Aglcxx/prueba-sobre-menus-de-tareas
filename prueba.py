

def mostrar_menu():
    print("=====MENU PRINCIPAL=====")
    print("1. Agregar tarea")
    print("2. Buscar tarea")
    print("3. Eliminar tarea")
    print("4. Actualizar estado")
    print("5. Mostrar tarea")
    print("6. Salir")
    print("========================")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Seleccione una opcion (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Error: la opcion debe estar entre 1 y 6.")
        except ValueError:
            print("Error: debe ingresar un numero entero.")

    return opcion

def validar_descripcion(valor):
    return valor.strip() != ""

def validar_prioridad(valor):
    return 1 <= valor <= 10

def validar_tiempo_estimado(valor):
    return valor > 0

def agregar_tarea(tareas):
    descripcion = input("Descripcion de la tarea: ")

    try:
        prioridad = int(input("Nivel de prioridad: "))
        tiempo_estimado = float(input("Tiempo estimado de resolucion: "))
    except ValueError:
        print("Error: los datos numericos no tienen el formato esperado.")
        
        return
    
    if not validar_descripcion(descripcion):
        print("Error: no puede estar vacio ni compuesto solo por espacios.")
    elif not validar_prioridad(prioridad):
        print("Error: debe ser un numero entero entre 1 y 10.")
    elif not validar_tiempo_estimado(tiempo_estimado):
        print("Error: debe ser un numero decimal mayor que cero.")
    else:
        nueva_tarea={
            "descripcion": descripcion.strip(),
            "prioridad": prioridad,
            "tiempo_estimado": tiempo_estimado,
            "indicador": False
        }
        tareas.append(nueva_tarea)
        print("Tarea agregada correctamente.")

def buscar_tarea(tareas, dato_busqueda):
    posicion = -1
    i = 0

    while i < len(tareas) and posicion == -1:
        if tareas [i]["descripcion"] == dato_busqueda:
            posicion = i
        i += 1

    return posicion

def eliminar_tarea(tareas):
    dato_busqueda = input("Ingrese el valor de la descripcion de la tarea a eliminar: ").strip()
    posicion = buscar_tarea(tareas, dato_busqueda)

    if posicion != -1:
        tareas.pop(posicion)
        print("Tarea eliminada correctamente.")
    else:
        print(f"El registro '{dato_busqueda}' no se encuentra registrado.")

def actualizar_estado(tareas):
    for tarea in tareas:
        if tarea ["prioridad"] >= 5:
            tarea ["indicador"] = True
        else:
            tarea ["indicador"] = False

def mostrar_tareas(tareas):
    actualizar_estado(tareas)
    print("===Lista de tareas===")

    if len(tareas) == 0:
        print("No hay registros")
    else:
        for tarea in tareas:
            print(f"Descripcion de la tarea: {tarea['descripcion']}")
            print(f"Nivel de prioridad: {tarea['prioridad']}")
            print(f"Tiempo estimado de resolucion:  {tarea['tiempo_estimado']}")
        
        if tarea ["indicador"]:
            print("Estado: COMPLETADA")
        else:
            print("Estado: PENDIENTE")
            print("******************")

        tareas = []
        continuar = True

        while continuar:
            mostrar_menu()
            opcion = leer_opcion()

        if opcion == 1:
            agregar_tarea(tareas)
        elif opcion == 2:
            dato_busqueda = input("Ingrese el valor de la descripcion de la tarea a buscar: ").strip()
            posicion = buscar_tareas(tareas, dato_busqueda)

            if posicion != -1:
                print("Registro encontrado: ")
                print(tareas[posicion])
            else:
                print("No se encontro registro solicitado")

        elif opcion == 3:
            eliminar_tarea(tareas)
        elif opcion == 4:
            actualizar_estado(tareas)
        else:
            continuar = False
            print("Gracias por usar el sistema. Vuelva Pronto")


    

