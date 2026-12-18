def leer_opcion():
    opcionValida = 0
    while opcionValida < 1 or opcionValida > 6:
        entrada = input("Ingrese opción: ").strip()
        try:
            opcionIngresada = int(entrada)
            if opcionIngresada < 1 or opcionIngresada > 6:
                print("Debe seleccionar una opción válida")
            else:
                opcionValida = opcionIngresada
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcionValida


def buscar_codigo(diccionario, codigo):
    codigoBuscado = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigoBuscado:
            return True
    return False


def unidades_categoria(herramientas, bodega, categoria):
    categoriaBuscada = categoria.strip().lower()
    totalUnidades = 0

    for codigoHerramienta, datos in herramientas.items():
        if datos[1].lower() == categoriaBuscada:
            if codigoHerramienta in bodega:
                totalUnidades += bodega[codigoHerramienta][1]

    print(f"El total de unidades disponibles es: {totalUnidades}")


def busqueda_precio(herramientas, bodega, p_min, p_max):
    resultados = []

    for codigoHerramienta, infoBodega in bodega.items():
        precioActual = infoBodega[0]
        unidadesActuales = infoBodega[1]

        if p_min <= precioActual <= p_max and unidadesActuales != 0:
            if codigoHerramienta in herramientas:
                nombreHerramienta = herramientas[codigoHerramienta][0]
                resultados.append(f"{nombreHerramienta}--{codigoHerramienta}")

    resultados.sort()

    if len(resultados) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print(f"Las herramientas encontradas son: {resultados}")


def actualizar_precio(bodega, codigo, nuevo_precio):
    codigoNormalizado = codigo.strip().upper()
    if not buscar_codigo(bodega, codigoNormalizado):
        return False

    for clave in list(bodega.keys()):
        if clave.upper() == codigoNormalizado:
            bodega[clave][0] = nuevo_precio
            return True
    return False


def validar_texto_no_vacio(valor):
    return isinstance(valor, str) and valor.strip() != ""


def validar_codigo(valor):
    return validar_texto_no_vacio(valor)


def validar_nombre(valor):
    return validar_texto_no_vacio(valor)


def validar_categoria(valor):
    return validar_texto_no_vacio(valor)


def validar_subcategoria(valor):
    return validar_texto_no_vacio(valor)


def validar_marca(valor):
    return validar_texto_no_vacio(valor)


def validar_pais_origen(valor):
    return validar_texto_no_vacio(valor)


def validar_es_electrica(valor):
    return isinstance(valor, str) and valor.strip().lower() in ("s", "n")


def validar_precio(valor):
    return isinstance(valor, int) and valor > 0


def validar_unidades(valor):
    return isinstance(valor, int) and valor >= 0


def agregar_herramienta(
    herramientas,
    bodega,
    codigo,
    nombre,
    categoria,
    subcategoria,
    marca,
    pais_origen,
    es_electrica,
    precio,
    unidades,
):
    codigoLimpio = codigo.strip().upper()
    if buscar_codigo(herramientas, codigoLimpio) or buscar_codigo(bodega, codigoLimpio):
        return False

    herramientas[codigoLimpio] = [
        nombre.strip(),
        categoria.strip(),
        subcategoria.strip(),
        marca.strip(),
        pais_origen.strip(),
        es_electrica,
    ]
    bodega[codigoLimpio] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    codigoLimpio = codigo.strip().upper()
    if not buscar_codigo(herramientas, codigoLimpio):
        return False

    for clave in list(herramientas.keys()):
        if clave.upper() == codigoLimpio:
            del herramientas[clave]
    for clave in list(bodega.keys()):
        if clave.upper() == codigoLimpio:
            del bodega[clave]
    return True


herramientas = {
    "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
    "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
    "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
    "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
    "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
    "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True],
}

bodega = {
    "H001": [89990, 8],
    "H002": [12990, 15],
    "H003": [149990, 3],
    "H004": [199990, 0],
    "H005": [34990, 6],
    "H006": [79990, 4],
}

opcionMenu = 0

while opcionMenu != 6:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")

    opcionMenu = leer_opcion()

    match opcionMenu:
        case 1:
            categoriaConsulta = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, categoriaConsulta)

        case 2:
            rangoValido = False
            precioMinimo = 0
            precioMaximo = 0

            while not rangoValido:
                try:
                    precioMinimo = int(input("Ingrese precio mínimo: "))
                    precioMaximo = int(input("Ingrese precio máximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                else:
                    if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    else:
                        rangoValido = True

            busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)

        case 3:
            repetirActualizacion = "s"
            while repetirActualizacion == "s":
                codigoActualizar = input("Ingrese código de la herramienta: ").strip().upper()
                try:
                    nuevoPrecio = int(input("Ingrese nuevo precio: "))
                except ValueError:
                    print("Debe ingresar un número entero válido.")
                else:
                    if not validar_precio(nuevoPrecio):
                        print("El precio debe ser mayor que cero.")
                    else:
                        actualizado = actualizar_precio(bodega, codigoActualizar, nuevoPrecio)
                        if actualizado:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")

                respuestaValida = False
                while not respuestaValida:
                    repetirActualizacion = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if repetirActualizacion in ("s", "n"):
                        respuestaValida = True
                    else:
                        print("Ingrese 's' o 'n'.")

        case 4:
            codigoNuevo = input("Ingrese código de la herramienta: ")
            nombreNuevo = input("Ingrese nombre: ")
            categoriaNueva = input("Ingrese categoría: ")
            subcategoriaNueva = input("Ingrese subcategoría: ")
            marcaNueva = input("Ingrese marca: ")
            paisNuevo = input("Ingrese país de origen: ")
            electricaTexto = input("¿Es eléctrica? (s/n): ")
            precioTexto = input("Ingrese precio: ")
            unidadesTexto = input("Ingrese unidades: ")

            if not validar_codigo(codigoNuevo):
                print("Código inválido.")
            elif not validar_nombre(nombreNuevo):
                print("Nombre inválido.")
            elif not validar_categoria(categoriaNueva):
                print("Categoría inválida.")
            elif not validar_subcategoria(subcategoriaNueva):
                print("Subcategoría inválida.")
            elif not validar_marca(marcaNueva):
                print("Marca inválida.")
            elif not validar_pais_origen(paisNuevo):
                print("País de origen inválido.")
            elif not validar_es_electrica(electricaTexto):
                print("Valor de eléctrica inválido (use 's' o 'n').")
            else:
                try:
                    precioNuevo = int(precioTexto)
                    unidadesNuevas = int(unidadesTexto)
                except ValueError:
                    print("Precio y unidades deben ser números enteros.")
                else:
                    if not validar_precio(precioNuevo):
                        print("El precio debe ser mayor que cero.")
                    elif not validar_unidades(unidadesNuevas):
                        print("Las unidades deben ser mayores o iguales a cero.")
                    else:
                        esElectricaBool = electricaTexto.strip().lower() == "s"
                        agregada = agregar_herramienta(
                            herramientas,
                            bodega,
                            codigoNuevo,
                            nombreNuevo,
                            categoriaNueva,
                            subcategoriaNueva,
                            marcaNueva,
                            paisNuevo,
                            esElectricaBool,
                            precioNuevo,
                            unidadesNuevas,
                        )
                        if agregada:
                            print("Herramienta agregada")
                        else:
                            print("El código ya existe")

        case 5:
            codigoEliminar = input("Ingrese código de la herramienta: ").strip().upper()
            eliminada = eliminar_herramienta(herramientas, bodega, codigoEliminar)
            if eliminada:
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        case 6:
            print("Programa finalizado.")