# Complejidad temporal: O(n)
# Complejidad espacial: O(n)
# Justificación: se recorre la lista de n tokens una sola vez y cada operación
# de pila (append y pop) toma O(1) amortizado. En el peor caso (cuando todos los
# operandos aparecen antes de los operadores), la pila almacena hasta (n + 1) / 2
# elementos simultáneamente, lo cual es O(n).

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for token in tokens:
            if token in {"+", "-", "*", "/"}:
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))
            else:
                stack.append(int(token))

        return stack[-1]
