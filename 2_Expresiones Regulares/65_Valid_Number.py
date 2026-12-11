# Complejidad temporal: O(n * log(M)) en el caso general, O(n) con denominadores acotados
# Complejidad espacial: O(n)
# Justificación: siendo n la longitud de la cadena y M el valor máximo del denominador
# acumulado, re.findall recorre la entrada en O(n) y guarda hasta O(n) fracciones en una
# lista. En cada iteración se suman dos fracciones y se calcula el MCD en O(log(M)); como
# se simplifica en cada paso y los denominadores de entrada son pequeños (1 a 10), el MCD
# queda acotado por una constante y el tiempo total es O(n).

import math
import re


class Solution:
    def fractionAddition(self, expression: str) -> str:
        # Encuentra todas las fracciones con su signo opcional
        fracciones = re.findall(r'[+-]?\d+/\d+', expression)

        num_total, den_total = 0, 1

        for frac in fracciones:
            num, den = re.split(r'/', frac)
            num, den = int(num), int(den)

            # Suma de fracciones cruzada
            num_total = (num_total * den) + (num * den_total)
            den_total = den_total * den

            # Simplificación mediante máximo común divisor
            mcd = math.gcd(abs(num_total), den_total)
            num_total //= mcd
            den_total //= mcd

        return f"{num_total}/{den_total}"
