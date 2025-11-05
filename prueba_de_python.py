def mostrar_menu():
    
        print("TOTEM CONCIERTO ROCK AND ROLL ")
        print("Entrada para ver Fortificados ")
        print("Entrada para ver illuminados ")
        print(" Mostrar Stock de entrada ")
        print("Salir.")

def comprar_entradas(concierto, stock):

        if stock:[concierto] ==0
        print("No quedan entradas para este concierto")
        return

nombre = input("Ingrese su Nombre: ")
if len(nombre) < 3:
        print("El nombre debe tener al menos 3 caracteres.")
        return

edad = int(input)("Ingrese su edad: ")
if edad < 18:
        print("Debe ser mayor de edad para poder comprar la entrada.")
        return

tipo_entrada = input("Tipo de cual entrada (vip o palco: ").upper()
if tipo_entrada not in ["vip", "palco"]:
        print("tipo de entrada invalida.")
        return

stock:[concierto] ==1 
comprar_entradas.append({"nombre": nombre, "edad": edad, "tipo": tipo, "concierto": })
print("Entrada Con logro exitoso.")

def mostrar_stock(stock):
        print("STOCK DISPONIBLE")
for c, s in stock. items():
        print("f{c}: {s} entradas disponibles":)



def main():
    stock = {"los fortificados": 3, "los iluminados": 3}
while True:
    mostrar_menu()
    try:
        op = int(input("Selecciona Alguna opcion: "))
    except ValueError:
        print("debes ingresar algun numero.")
        continue

    if op ==1:
        comprar_entradas("los fortificados", stock)
    elif op ==2:
        comprar_entradas("los iluminados", stock)
    elif op ==3:
        mostrar_stock(stock)
    elif op ==4:
        print("El programa ha finalizado.")
        break
    else:
        ("Opcion No valida.")

compras = []
main = ()


        
        







     

