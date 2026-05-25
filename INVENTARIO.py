#matriz con la informacion de 5 articulos(codigo de articulo,nombre,stock actual,stock minimo requerido)
inventario=[[101,"camisas",5,20],
            [102,"pantalones",15,10],
            [103,"zapatos",8,15],
            [104,"gorras",30,25],
            [105,"medias",2,12]]

#modulo o funcion para determinar la cantidad exacta a pedir
def calcular_cantidad_pedido(stock_actual, stock_minimo_requerido):
    if stock_actual < stock_minimo_requerido:
        return stock_minimo_requerido - stock_actual
    else:
        return 0
    

#salida
print("|==========LISTA DE PEDIDOS==========|")
for articulo in inventario:
    codigo_articulo = articulo[0]
    nombre_articulo = articulo[1]
    stock_actual = articulo[2]
    stock_minimo_requerido = articulo[3]
    
    pedido = calcular_cantidad_pedido(stock_actual, stock_minimo_requerido)

    print(f"{nombre_articulo:<20}|{pedido}") 



    

    
    
