# Complejidad temporal: O(n)
# Complejidad espacial: O(n)
# Justificación: se recorre la lista una sola vez haciendo búsquedas e inserciones
# en tiempo O(1) promedio dentro del diccionario, el cual puede llegar a almacenar
# hasta n elementos en el peor caso.

class Solution(object):
    def twoSum(self, nums, target):
        vistos = {}
        for i, num in enumerate(nums):
            complemento = target - num
            if complemento in vistos:
                return [vistos[complemento], i]
            vistos[num] = i
