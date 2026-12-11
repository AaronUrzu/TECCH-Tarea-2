# Complejidad temporal: O(n * m)
# Complejidad espacial: O(n * m)
# Justificación: siendo n el número de correos y m la longitud máxima de cada correo,
# re.split y re.sub recorren cada cadena en tiempo lineal O(m), por lo que procesar
# los n correos toma O(n * m). En el peor caso, todos los correos normalizados son
# distintos y el conjunto almacena O(n * m) caracteres en total.

import re


class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        unicos = set()
        for email in emails:
            # Separar el nombre local y el dominio
            local, dominio = re.split(r'@', email)
            # Descartar todo lo que sigue al '+'
            local = re.sub(r'\+.*', '', local)
            # Eliminar los puntos del nombre local
            local = re.sub(r'\.', '', local)

            unicos.add(f"{local}@{dominio}")

        return len(unicos)
