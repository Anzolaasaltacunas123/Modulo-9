
"""Script que demuestra el uso de utilidades de texto sin necesidad de un módulo externo."""

import re
from collections import Counter

def contar_palabras(texto):
    """Cuenta el número de palabras en un texto."""
    palabras = re.findall(r'\b\w+\b', texto.lower())
    return len(palabras)

def palabras_frecuentes(texto, n=5):
    """Devuelve las n palabras más frecuentes en el texto."""
    palabras = re.findall(r'\b\w+\b', texto.lower())
    contador = Counter(palabras)
    return contador.most_common(n)

def es_palindromo(frase):
    """Verifica si una frase es un palíndromo."""

    frase_limpia = re.sub(r'[^a-zA-Z0-9]', '', frase.lower())
    return frase_limpia == frase_limpia[::-1]



texto = """
Python es un lenguaje de programación interpretado cuya filosofía hace
hincapié en la legibilidad de su código. Se trata de un lenguaje de programación
multiparadigma, ya que soporta orientación a objetos, programación imperativa y,
en menor medida, programación funcional. Es un lenguaje interpretado, dinámico y multiplataforma.
"""


num_palabras = contar_palabras(texto)
print(f"El texto contiene {num_palabras} palabras.\n")


frecuentes = palabras_frecuentes(texto)
print("Las 5 palabras más frecuentes son:")
for palabra, frecuencia in frecuentes:
    print(f" - {palabra}: {frecuencia} veces")
print()

ejemplos = ["Anita lava la tina", "Python", "Radar", "Reconocer"]

for ejemplo in ejemplos:
    if es_palindromo(ejemplo):
        print(f"'{ejemplo}' es un palíndromo.")
    else:
        print(f"'{ejemplo}' no es un palíndromo.")
