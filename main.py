# Ejercicio 1
print(" - Ejercicio 1 - ")
def recibir():
 name = input(f'{' Ingrese su nombre: '}')
 print(f'Hola {name}')

#recibir()


# Ejercicio 2
print(" - Ejercicio 2 - ")
def numero_no_contiene_digitos(numero, 
digitos_prohibidos):
  for digito in str(numero):
        for digito_prohibido in map(str,digitos_prohibidos):
            if digito == digito_prohibido:
                return False

  return True
 
 
#print(numero_no_contiene_digitos(12345678, []))
#print(numero_no_contiene_digitos(12345678, [15, 16 , 9]))
#print(numero_no_contiene_digitos(12345678, [5, 6 , 0]))

# Ejercicio 3
print(" - Ejercicio 3 - ")
def invertir_palabras(entrada):
   entrada_a_lista = entrada.split(',')
   entrada_a_lista.reverse()
   return ','.join(entrada_a_lista)

#print(invertir_palabras('Hola,Mundo'))



# Ejercicio 4
print(" - Ejercicio 4 - ")
def numeros_pares_elevados(entrada):
   num_al_cuadrado = []
   for digito in entrada:
        if digito % 2 == 0:
            num_al_cuadrado.append(digito ** 2)
   print(num_al_cuadrado)
   

#numeros_pares_elevados([1,2,3,4])
#numeros_pares_elevados([1,3,5])
#numeros_pares_elevados([1,2,3,4,5,6,7,8,9,0])


# Ejercicio 5
print(" - Ejercicio 5 - ")
def edad_valida(edad):
    try:
        if not isinstance(edad, int):
            return False
        return 1 < edad < 120
    except TypeError: 
       return False

print(edad_valida(1))
print(edad_valida(5))
print(edad_valida('5'))
print(edad_valida(125))
print(edad_valida(10.5))

# Ejercicio 5
print(" - Ejercicio 5b - ")
def edad_valida(edad):
    try:
        if type(edad) != int:
            raise TypeError
        return 1 < edad < 120
    except TypeError:
       #print(f'type error {edad}')
       return False

print(edad_valida(1))
print(edad_valida(5))
print(edad_valida('5'))
print(edad_valida(125))
print(edad_valida(10.5))