def validar_codigo(codigo, libros, prestamos):
    if not codigo or codigo.strip() == "":
        return False
    for k in libros.keys():
        if k.lower() == codigo.lower():
            return False
    return True

def validar_titulo(titulo):
    return bool(titulo and titulo.strip() != "")

def validar_autor(autor):
    return bool(autor and autor.strip() != "")

def validar_genero(genero):
    return bool(genero and genero.strip() != "")

def validar_ano(ano_str):
    try:
        val = int(ano_str)
        return val > 0
      except ValueError:
        return False

def validar_editorial(editorial):
    return bool(editorial and editorial.strip() != "")

def validar_es_novedad(es_novedad_str):
    return es_novedad_str.lower() in ['s', 'n']

def validar_precio_multa(precio_str):
    try:
        val = int(precio_str)
        return val > 0
    except ValueError:
        return False

def validar_copias_disponibles(copias_str):
    try:
        val = int(precio_str)
        return val >= 0
    except ValueError:
        return False

def leer_opcion():
    while True:
        try:
            entrada = input ("Ingrese opción: ")
            opcion = int(entrada)
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
                print("Debe seleccionar una opción válida")

def copias_genero(genero, libros, prestamos):
    total_copias = 0
    genero_buscado = genero.lower()
    for codigo, datos in range (len(libros)):
        if datos == genero_buscado:
            if codigo in prestamos:
        total_copias += prestamos[codigo][1]
    print(f"Total copias disponibles para el género '{genero}': {total_copias}"

def busqueda_multa(multa_min, multa_max, libros, prestamos):
    resultados = []
    for codigo, datos_p in prestamos.items():
        precio_multa = datos_p[0]
        copias_disp = datos_p[1]
        if multa_min <= precio_multa <= multa_max and copias_disp > 0:
            if codigo in libros:
                titulo = libros[codigo][0]
                resultados.append(f"{titulo}--{codigo}")

    if not resultados:
        print("No hay libros en ese rango de multa.")
    else:
        resultados.sort()

    for item in resultados:
      print(item)
        
def actualizar_multa(codigo, nueva_multa, prestamos):
    if not buscar_codigo(codigo, prestamos):
        return False
    
    for k in prestamos.keys():
        if k.lower() == codigo.lower():
            prestamos[k][0] = nueva_multa
            return True

    return False

def buscar_codigo(codigo, prestamos):
    for k in prestamos.keys():
        if k.lower() == codigo.lower():
            return True
    return False

def agregar_libro(codigo, titulo, autor, genero, ano, editorial, es_novedad, precio_multa, copias_disponibles, libros, prestamos):
    for k in libros.keys():
        if k.lower() == codigo.lower():
            return False
        
    libros[codigo] = [titulo, autor, genero, ano, editorial, es_novedad]
    prestamos[codigo] = [precio_multa, copias_disponibles]

    return True

def eliminar_libro(codigo, libros, prestamos):
    if not buscar_codigo(codigo, prestamos):
        return False

    clave_real = None
    for k in prestamos.keys():
        if k.lower() == codigo.lower():
            clave_real = k
            break
        
    if clave_real:
        del libros[clave_real]
        del prestamos[clave_real]
        return True
    
    return False



libros = {
    'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
    'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
    'L003': ['Mar y Viento', 'C. Silva', 'poesía', 2017, 'Litoral', False],
    'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
    'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
    'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False]}

prestamos = {
    'L001': [500, 4],
    'L002': [700, 0],
    'L003': [300, 10],
    'L004': [400, 2],
    'L005': [600, 1],
    'L006': [350, 6]}


while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Copias por género")
    print("2. Búsqueda de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    print("====================================")
    
    opcion = leer_opcion()

    if opcion == 1:
        
        genero = input("Ingrese género a consultar: ")
        copias_genero = (genero, libros, prestamos)

    elif opcion == 2:

        val_min_str = input("Ingrese el valor mínimo de multa: ")
        val_max_str = input("Ingrese el valor máximo de multa: ")

        try:
            m_min = int(val_min_str)
            m_max = int(val_max_str)
            if m_min >= 0 and m_max >= 0 and m_min <= m_max:
                busqueda_multa(m_min, m_max, libros, prestamos)
            else:
                print("No hay libros en ese rango de multa.")
        except ValueError:
                print("Debe ingresar valores enteros.")

    elif opcion == 3:

        codigo = input ("Ingrese el código del libro: ")
        nueva_multa_str = int ( input("Ingrese nueva multa: "))

        try:
            nueva_multa = int(nueva_multa_str)
            if nueva_multa > 0:    
            while True:
                confirmar = input("¿Desea actualizar otra multa (s/n)?: ").lower()
                if confirmar == 's':
                    
                    codigo = input("Ingrese el código del libro a actualizar: ")
                    nueva_multa_str = input("Ingrese el nuevo valor de la multa: ")
                    nueva_multa = int(nueva_multa_str)
                continue
                elif confirmar == 'n':

                    break

            exito = actualizar_multa(codigo, nueva_multa, prestamos)
            if exito:
                print("Multa actualizada")
            else:
                print("El código no existe")
            else:
                
          print("La multa debe ser un número entero mayor que cero.")

        except ValueError:

            print("La multa debe ser un número entero válido.")
        
    elif opcion == 4:

        c_cod = input("Código: ")
        c_tit = input("Título: ")
        c_aut = input("Autor: ")
        c_gen = input("Género: ")
        c_ano = input("Año de publicación: ")
        c_edi = input("Editorial: ")
        c_nov = input("Es novedad (s/n): ")
        c_mul = input("Precio multa: ")
        c_cop = input("Copias disponibles: ")

        if not validar_codigo(c_cod, libros, prestamos):
            print("Error en validación de código o ya existe.")
            continue

        if not validar_titulo(c_tit):
            print("Error en validación de título.")
            continue
        
        if not validar_autor(c_aut):
            print("Error en validación de autor.")
            continue

        if not validar_genero(c_gen):
            print("Error en validación de género.")
            continue

        if not validar_ano(c_ano):
            print("Error en validación de año.")
            continue

        if not validar_editorial(c_edi):
            print("Error en validación de editorial.")
            continue

        if not validar_es_novedad(c_nov):
            print("Error en validación de novedad.")
            continue

        if not validar_precio_multa(c_mul):
            print("Error en validación de precio de multa.")
            continue

        if not validar_copias_disponibles(c_cop):
            print("Error en validación de copias disponibles.")
            continue


        exito = agregar_libro(c_cod, c_tit, c_aut, c_gen, ano_int, c_edi, nov_bool, mul_int, cop_int, libros, prestamos)

        if exito:
            print("Libro agregado")
        else:
            print("El código ya existe")
            
    elif opcion == 5:

        codigo = input("Ingrese el código del libro que desea eliminar: ")
        exito = eliminar_libro(codigo, libros, prestamos)
        if exito:
            print("Libro eliminado")
        else:
            print("El código no existe")
         
    elif opcion == 6:

        print("Programa finalizado.")
        break
