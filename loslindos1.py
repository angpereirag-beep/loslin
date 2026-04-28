descuento = 0
subtotal = 0
print('''
    Producto          Unidades de medida          Precio
    -----------------------------------------------------
    1-)Lipigas        15 Kilos                    $15.500
    2-)Gasco          11 Kilos                    $10.000
    3-)Gasco          15 Kilos                    $13.000
    4-)Abastible      45 Kilos                    $45.000
    ''')
opcion = int(input("Seleccione: "))
if opcion <= 0 or opcion > 4:
    print("Opcion inválida")
else: 
    cantidad = int(input("¿Cantidad de cilindros?: "))
    if cantidad <= 0:
        print("Ingreso cantidad negativa")
    else: 
        if opcion == 1:
            subtotal = 15500 * cantidad
        elif opcion == 2:
            subtotal = 10000 * cantidad
        elif opcion == 3:
            subtotal = 13000 * cantidad
        else:
            subtotal = 45000 * cantidad
        print(f"Su subtotal es de {subtotal}")
        if cantidad >= 3 and opcion != 2:
            if opcion == 1:
                descuento = subtotal * 0.1
            elif opcion == 3:
                descuento = subtotal * 0.05
            else:
                descuento = subtotal * 0.03
        print(f"Sub Total: {subtotal}")
        print(f"Descuento: {descuento}")
        iva= (subtotal-descuento*0.19)
        print(f"IVA: {iva}")
        print(f"Total {subtotal-descuento+iva}")
        
            