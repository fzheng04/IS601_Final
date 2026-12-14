from math import isfinite
from statistics import mean

from app.schemas import CalculationStatistics


def calculate_statistics(calculations):
    counts = {
        "add": 0,
        "subtract": 0,
        "multiply": 0,
        "divide": 0,
    }

    results = []

    for calculation in calculations:
        counts[calculation.type] += 1

        if (
            calculation.result is not None
            and isfinite(calculation.result)
        ):
            results.append(calculation.result)

    total = len(calculations)

    return CalculationStatistics(
        total_calculations=total,
        average_result=mean(results) if results else None,
        operation_counts=counts,
        most_used_operation=(
            max(counts, key=counts.get) if total else None
        ),
        unique_operations=sum(
            count > 0 for count in counts.values()
        ),
    )