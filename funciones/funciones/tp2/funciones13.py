def pedir_numero():
   while True:
      try:
        numero = int(input("Ingrese un número entero: "))
        return numero
      except:
         print('ERROR')

def ingresar_flotante():
    while True:
        try:
           flotante = float(input('ingrese numero con coma:'))
           return flotante
        except:
           print('ERROR')

def ingresar_string():
    while True:
       
       try:
          string = input('ingrese un dato:')
          return string
       except:
          print('ERROR')

pedir_numero()
ingresar_flotante()
ingresar_string()