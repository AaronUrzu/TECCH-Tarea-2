# Complejidad temporal: O(n)
# Complejidad espacial: O(1)
# Justificación: siendo n la longitud de la cadena, el patrón tiene tamaño constante
# y no contiene cuantificadores anidados, por lo que re.fullmatch valida la cadena
# en tiempo lineal O(n) sin crear estructuras auxiliares dependientes de n.

import re


class Solution:
    def isNumber(self, s: str) -> bool:
        # [+-]? evalúa el signo inicial opcional
        # (\d+(\.\d*)?|\.\d+) evalúa enteros o decimales válidos
        # ([eE][+-]?\d+)? evalúa la notación científica opcional
        patron = r'[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?'

        # re.fullmatch asegura que toda la cadena coincida con el formato
        return bool(re.fullmatch(patron, s))
