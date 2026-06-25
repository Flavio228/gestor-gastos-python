gastos = []

while True:
    print("====== GESTOR DE GASTOS ======")
    print("1. Añadir gasto.")
    print("2. Ver todos los gastos.")
    print("3. Mostrar total gastado.")
    print("4. Filtrar gasto por categoría.")
    print("5. Salir.")

    opcion = 0
    try:
        opcion = int(input("Elige una opción: "))
    except ValueError:
        print("Debes introducir un número. ")
        continue 

    if opcion == 1:
        descripcion = input("Introduce descripción del gasto: ")
        try:
            cantidad = float(input("Introduce Cantidad del gasto: "))
        except ValueError:
            print("Debes introducir la cantidad en números.")
            continue
            
        categoria = input("Introduce la categoría: ") 

        nuevo_gasto = {
            "descripcion": descripcion,
            "cantidad": cantidad,
            "categoria": categoria
        }

        gastos.append(nuevo_gasto)
        print("Gasto añadido correctamente.")


    elif opcion == 2:
        if len(gastos) == 0:
            print("No existe ningún gasto.")
        else:
            for gasto in gastos:
                print(f"-----------------------------")
                print(f"Descripción: {gasto['descripcion']}")
                print(f"Cantidad: {gasto['cantidad']}")    
                print(f"Categoría: {gasto['categoria']}")    
                print(f"-----------------------------")

    elif opcion == 3:
        if len(gastos) == 0:
            print("El total gastado es: 0")
            continue
        total = 0
        for gasto in gastos:
            total = total + gasto["cantidad"]
        print(f"El total gastado es: {total}€.") 

    elif opcion == 4:
        if len(gastos) == 0:
            print("No hay ningún gasto registrado.")
            continue

        busqueda = input("Introduce la categoría a buscar: ")

        encontrada = False
        total_categoria = 0
        for gasto in gastos:
            if gasto["categoria"].lower()  == busqueda.lower():
                print(f"-----------------------------")
                print(f"Descripción: {gasto['descripcion']}")
                print(f"Cantidad: {gasto['cantidad']}")    
                print(f"Categoría: {gasto['categoria']}")    
                print(f"-----------------------------")
                encontrada = True
                total_categoria = total_categoria + gasto["cantidad"]
                
        if encontrada == True:
            print(f"La suma de lo gastado en esta categoría es: {total_categoria}€.")
        else:
            print("No hay gastos en esa categoría.")        

    elif opcion == 5:
        print("Nos vemos cuando vuelvas a gastar...") 
        break
    else:
        print("Opción no válida.")       
              

    

