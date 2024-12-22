import pytest
from collections import Counter
from index import ArrayManipulator


@pytest.fixture
def sample_array():
    return [3, 6, 8, 3, 2, 5, 6, 8, 8]


def test_heap_sort(sample_array):
    manipulator = ArrayManipulator(sample_array.copy())
    manipulator.heap_sort()
    assert manipulator.array == sorted(sample_array)


def test_bubble_sort(sample_array):
    manipulator = ArrayManipulator(sample_array.copy())
    manipulator.bubble_sort()
    assert manipulator.array == sorted(sample_array)


def test_quick_sort(sample_array):
    manipulator = ArrayManipulator(sample_array.copy())
    sorted_array = manipulator.quick_sort()
    assert sorted_array == sorted(sample_array)


def test_get_maximum(sample_array):
    manipulator = ArrayManipulator(sample_array)
    max_value = manipulator.get_maximum()
    assert max_value == max(sample_array)


def test_most_frequent_element(sample_array):
    manipulator = ArrayManipulator(sample_array)
    most_frequent = manipulator.most_frequent_element()
    assert most_frequent == (8, 3)  # (элемент, количество)


@pytest.mark.parametrize("input_array, expected", [
    ([1, 2, 3], (1, 1)),
    ([1, 1, 2, 2, 3], (1, 2)),
    ([5, 5, 5, 6, 6], (5, 3)),
])
def test_most_frequent_element_parametrized(input_array, expected):
    manipulator = ArrayManipulator(input_array)
    most_frequent = manipulator.most_frequent_element()
    assert most_frequent == expected


@pytest.mark.parametrize("input_array", [
    [],  # Пустой массив
    [1],  # Массив из одного элемента
])
def test_get_maximum_empty_or_single(input_array):
    manipulator = ArrayManipulator(input_array)
    max_value = manipulator.get_maximum()
    assert max_value is None if not input_array else max(input_array)


def test_heap_sort_with_mock(mocker):
    mock_heapify = mocker.patch.object(ArrayManipulator, 'heapify', return_value=None)

    manipulator = ArrayManipulator([3, 1, 2])
    manipulator.heap_sort()

    mock_heapify.assert_called()  # Проверяем, что метод heapify был вызван


# def test_bubble_sort_with_stubs(mocker):
#     mock_sorted = mocker.patch('builtins.sorted', return_value=[1, 2, 3])
#
#     manipulator = ArrayManipulator([3, 2, 1])
#     manipulator.bubble_sort()
#
#     assert manipulator.array == [1, 2, 3]
#     mock_sorted.assert_called_once()


def test_quick_sort_with_empty():
    manipulator = ArrayManipulator([])
    sorted_array = manipulator.quick_sort()
    assert sorted_array == []


@pytest.mark.parametrize("input_array", [
    [1.5, 2.5, 3.5],
    [0.1, 0.2],
])
def test_quick_sort_float(input_array):
    manipulator = ArrayManipulator(input_array)
    sorted_array = manipulator.quick_sort()
    assert sorted_array == sorted(input_array)


if __name__ == "__main__":
    pytest.main()