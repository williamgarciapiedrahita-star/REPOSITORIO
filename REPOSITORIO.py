print("inicio de proyecto")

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

