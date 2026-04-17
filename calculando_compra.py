print(f"Este es un programa que me ayuda a manejar mi presupuesto.")

productos = []
alimentos = []
ropa = []
servicios = []
aseo_personal_y_limpieza = []
ocio = []
total_ocio = []
total_alimentos = []
total_ropa = []
total_servicios = []
total_aseo_personal_y_limpieza = []
capital = int(input("Capital: "))
def calcular(producto: int, cantidad: int) -> int:
    precio_total = producto * cantidad
    return precio_total
def ahorrar(dinero: int) -> int:
    ahorro = dinero * 0.9
    return ahorro

menu = int(input(""" --- MENÚ ---
 1. Manejar presupuesto
 2. Salir
 Ingrese su opción: """))

if menu == 1:
    pregunta = input("""¿Vas a comprar algo? Sí/No
 Ingrese su opción: """).lower()
    if pregunta == "si":
     while True:
      categoria = int(input(""" --- CATEGORÍAS --- 
      1. Alimentos
      2. Ropa
      3. Servicios
      4. Productos de aseo personal y limpieza
      5. Ocio
      
      
      Ingrese su opción: """))
      
      if categoria == 1:
          while True:
            print("¡Vamos a comprar alimentos!")
            producto = input("Nombre del producto: ")
            alimentos.append(producto)
            precio_unidad = int(input("Precio: "))
            cantidad = int(input("Cantidad de producto: "))
            total = calcular(precio_unidad, cantidad)
            total_alimentos.append(total)
            productos.append(total) 
            semaforo = input("¿Deseas comprar más alimentos? Sí/No: ").lower()
            if semaforo == "no":
             break  
      
      
      elif categoria == 2:
         while True:
          print("¡Vamos a comprar ropa!")
          prenda = input("Nombre del producto: ")
          ropa.append(prenda)
          precio_unidad = int(input("Precio: "))
          cantidad = int(input("Cantidad de producto: "))
          total = calcular(precio_unidad, cantidad)
          total_ropa.append(total)
          productos.append(total)
          semaforo = input("¿Deseas comprar más ropa? Sí/No: ").lower()
          if semaforo == "no":
           break    
       
      elif categoria == 3:
          while True:
            print("¡Vamos a comprar servicios!")
            servicio = input("Nombre del servicio: ")
            servicios.append(servicio)
            precio_unidad = int(input("Precio: "))
            total = calcular(precio_unidad, cantidad=1)
            total_servicios.append(total)
            productos.append(total)
            semaforo = input("¿Deseas comprar más servicios? Sí/No: ").lower()
            if semaforo == "no":
             break
      elif categoria == 4:
            while True:
                print("¡Vamos a comprar productos de aseo personal y limpieza!")
                producto = input("Nombre del producto: ")
                aseo_personal_y_limpieza.append(producto)
                precio_unidad = int(input("Precio: "))
                cantidad = int(input("Cantidad de producto: "))
                total = calcular(precio_unidad, cantidad)
                total_aseo_personal_y_limpieza.append(total)
                productos.append(total)
                semaforo = input("¿Deseas comprar más productos de aseo personal y limpieza? Sí/No: ").lower()
                if semaforo == "no":
                 break
      elif categoria == 5:
        while True:
            print("¡Vamos a comprar productos de ocio!")
            producto = input("Nombre del producto o servicio: ")
            ocio.append(producto)
            precio_unidad = int(input("Precio: "))
            cantidad = int(input("Cantidad de producto o servicio: "))
            total = calcular(precio_unidad, cantidad)
            total_ocio.append(total)
            productos.append(total)
            
            semaforo = input("¿Deseas comprar más productos de ocio? Sí/No: ").lower()
            if semaforo == "no":
                break
      
      else:
        print("Opción no válida, por favor ingresa una opción correcta.")
        continue
      semaforo_final = input("¿Deseas comprar algo más? Sí/No: ").lower()
      if semaforo_final == "no":
        print()
        print("¡Gracias por usar el programa! Espero que te haya ayudado a manejar tu presupuesto.")
        break
    else:
        print()
        print("Que bien que no vas a comprar nada, así ahorras más dinero.")
     
elif menu == 2:
    print("Vas a salir del programa, no se ha registrado ningún gasto.")
    
else:
    print("Opción no válida, por favor ingresa una opción correcta.")    
presupuesto_total = sum(productos)
dinero_restante = capital - presupuesto_total
print()
if menu <= 2:
    print(f"Categoría de alimentos: {alimentos}")
    print(f"Categoría de ropa: {ropa}")
    print(f"Categoría de servicios: {servicios}")
    print(f"Categoría de aseo personal y limpieza: {aseo_personal_y_limpieza}")
    print(f"Categoría de ocio: {ocio}")
    print(f"Total gastado en alimentos: {sum(total_alimentos)}")
    print(f"Total gastado en ropa: {sum(total_ropa)}")
    print(f"Total gastado en servicios: {sum(total_servicios)}")
    print(f"Total gastado en aseo personal y limpieza: {sum(total_aseo_personal_y_limpieza)}")
    print(f"Total gastado en ocio: {sum(total_ocio)}")
    print(f"Presupuesto esperado: {presupuesto_total}")
    if presupuesto_total > capital:
        print("¡Cuidado! Has gastado más de lo que tienes en tu capital.")
        print(f"Dinero faltante: {presupuesto_total - capital}")
    else:
        print(f"Dinero restante: {dinero_restante}")
        print(f"Dinero a ahorrar: {ahorrar(dinero_restante)}")
