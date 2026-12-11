# Complejidad temporal: O(n)
# Complejidad espacial: O(n)
# Justificación: se recorre la lista de temperaturas una sola vez y cada índice
# se apila y desapila a lo sumo una vez con operaciones O(1) amortizado, por lo
# que el ciclo while interno no excede n iteraciones en total. En espacio, tanto
# la lista de salida como la pila pueden llegar a almacenar n elementos (en la
# pila ocurre en el peor caso cuando las temperaturas son decrecientes o iguales).

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                prev_index = stack.pop()
                answer[prev_index] = i - prev_index

            stack.append(i)

        return answer
