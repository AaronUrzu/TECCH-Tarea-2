# Complejidad temporal: O(n log n)
# Complejidad espacial: O(n)
# Justificación: ordenar los intervalos con sort() (Timsort) domina el tiempo con
# O(n log n) y el recorrido lineal posterior toma O(n). En espacio, la lista de
# intervalos fusionados y el ordenamiento interno pueden requerir hasta O(n)
# memoria cuando no hay traslapes.

class Solution(object):
    def merge(self, intervals):
        if not intervals:
            return []

        intervals.sort(key=lambda x: x[0])
        fusionados = [intervals[0]]

        for i in range(1, len(intervals)):
            intervalo = intervals[i]
            if intervalo[0] <= fusionados[-1][1]:
                fusionados[-1][1] = max(fusionados[-1][1], intervalo[1])
            else:
                fusionados.append(intervalo)

        return fusionados
