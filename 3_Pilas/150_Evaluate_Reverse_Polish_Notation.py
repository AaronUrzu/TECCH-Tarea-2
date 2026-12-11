# Complejidad temporal: O(n)
# Complejidad espacial: O(n)
# Justificación: se recorre la cadena de longitud n una sola vez y cada operación
# de pila (append y pop) toma O(1) amortizado. En el peor caso (cuando todos los
# caracteres son de apertura, como "(((["), la pila almacena los n elementos.

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for c in s:
            if c in pairs.values():
                stack.append(c)
            else:
                if not stack or stack[-1] != pairs[c]:
                    return False
                stack.pop()

        return not stack
