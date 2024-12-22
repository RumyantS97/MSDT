from collections import Counter

class ArrayManipulator:
    def __init__(self, array):
        self.array = array

    def heapify(self, arr, n, i):
        """Преобразует массив в кучу."""
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and arr[left] > arr[largest]:
            largest = left

        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            self.heapify(arr, n, largest)

    def heap_sort(self):
        """Сортировка массива методом кучи."""
        n = len(self.array)

        for i in range(n // 2 - 1, -1, -1):
            self.heapify(self.array, n, i)

        for i in range(n - 1, 0, -1):
            self.array[i], self.array[0] = self.array[0], self.array[i]
            self.heapify(self.array, i, 0)

    def bubble_sort(self):
        """Сортировка массива пузырьком."""
        n = len(self.array)
        for i in range(n):
            for j in range(0, n-i-1):
                if self.array[j] > self.array[j+1]:
                    self.array[j], self.array[j+1] = self.array[j+1], self.array[j]

    def quick_sort(self, arr=None):
        """Сортировка массива быстрой сортировкой."""
        if arr is None:
            arr = self.array

        if len(arr) <= 1:
            return arr
        else:
            pivot = arr[len(arr) // 2]
            left = [x for x in arr if x < pivot]
            middle = [x for x in arr if x == pivot]
            right = [x for x in arr if x > pivot]
            return self.quick_sort(left) + middle + self.quick_sort(right)

    def get_maximum(self):
        """Возвращает самое большое число в массиве."""
        if not self.array:
            return None
        return max(self.array)

    def most_frequent_element(self):
        """Возвращает самый частый элемент в массиве."""
        if not self.array:
            return None
        counter = Counter(self.array)
        return counter.most_common(1)[0]

# Пример использования класса
if __name__ == "__main__":
    array = [3, 6, 8, 3, 2, 5, 6, 8, 8]
    manipulator = ArrayManipulator(array)

    # Сортировка методом кучи
    manipulator.heap_sort()
    print("Сортировка методом кучи:", manipulator.array)

    # Сортировка пузырьком
    manipulator.array = array  # Сбросим массив для повторного использования
    manipulator.bubble_sort()
    print("Сортировка пузырьком:", manipulator.array)

    # Быстрая сортировка
    manipulator.array = array  # Сбросим массив для повторного использования
    sorted_array = manipulator.quick_sort()
    print("Быстрая сортировка:", sorted_array)

    # Самое большое число
    max_value = manipulator.get_maximum()
    print("Самое большое число:", max_value)

    # Самый частый элемент
    most_frequent = manipulator.most_frequent_element()
    print("Самый частый элемент:", most_frequent)
    