from types import SimpleNamespace

from app.statistics import calculate_statistics


def test_calculation_statistics():
    calculations = [
        SimpleNamespace(type="add", result=15),
        SimpleNamespace(type="add", result=25),
        SimpleNamespace(type="multiply", result=20),
    ]

    stats = calculate_statistics(calculations)

    assert stats.total_calculations == 3
    assert stats.average_result == 20
    assert stats.most_used_operation == "add"
    assert stats.unique_operations == 2
    assert stats.operation_counts["add"] == 2
    assert stats.operation_counts["multiply"] == 1
    assert stats.operation_counts["divide"] == 0


def test_empty_statistics():
    stats = calculate_statistics([])

    assert stats.total_calculations == 0
    assert stats.average_result is None
    assert stats.most_used_operation is None
    assert stats.unique_operations == 0
    assert sum(stats.operation_counts.values()) == 0


def test_missing_result():
    calculations = [
        SimpleNamespace(type="add", result=None),
        SimpleNamespace(type="subtract", result=10),
    ]

    stats = calculate_statistics(calculations)

    assert stats.total_calculations == 2
    assert stats.average_result == 10


def test_negative_results():
    calculations = [
        SimpleNamespace(type="subtract", result=-10),
        SimpleNamespace(type="subtract", result=-20),
    ]

    stats = calculate_statistics(calculations)

    assert stats.average_result == -15
    assert stats.most_used_operation == "subtract"


def test_operation_tie():
    calculations = [
        SimpleNamespace(type="add", result=10),
        SimpleNamespace(type="multiply", result=20),
    ]

    stats = calculate_statistics(calculations)

    assert stats.most_used_operation == "add"
    assert stats.unique_operations == 2


def test_non_finite_results():
    calculations = [
        SimpleNamespace(type="add", result=float("inf")),
        SimpleNamespace(type="multiply", result=float("nan")),
        SimpleNamespace(type="subtract", result=10),
    ]

    stats = calculate_statistics(calculations)

    assert stats.total_calculations == 3
    assert stats.average_result == 10


def test_all_results_missing():
    calculations = [
        SimpleNamespace(type="add", result=None),
        SimpleNamespace(type="divide", result=None),
    ]

    stats = calculate_statistics(calculations)

    assert stats.total_calculations == 2
    assert stats.average_result is None