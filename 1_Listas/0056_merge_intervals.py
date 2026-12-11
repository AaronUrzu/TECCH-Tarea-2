# Complejidad temporal: O(n)
# Complejidad espacial: O(1) auxiliar, O(n) contando la lista de salida
# Justificación: se realizan dos recorridos lineales independientes sobre la lista
# (productos acumulados por la izquierda y por la derecha) sin usar división.
# Además del arreglo de resultado de tamaño n, solo se utilizan variables escalares.

class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        res = [1] * n

        acumulado_izq = 1
        for i in range(n):
            res[i] = acumulado_izq
            acumulado_izq *= nums[i]

        acumulado_der = 1
        for i in range(n - 1, -1, -1):
            res[i] *= acumulado_der
            acumulado_der *= nums[i]

        return res
