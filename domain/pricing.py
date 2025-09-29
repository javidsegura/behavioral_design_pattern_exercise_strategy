from __future__ import annotations
from dataclasses import dataclass
from abc import ABC, abstractmethod


@dataclass(frozen=True)
class LineItem:
    sku: str
    qty: int
    unit_price: float


class PricingStrategy(ABC):
    # TODO: Define the common interface for all pricing strategies.
    # This should include a method that takes pricing parameters and returns a calculated value.
    pass


class NoDiscount(PricingStrategy):
    # TODO: Implement a strategy that returns the original value without changes
    pass


class PercentageDiscount(PricingStrategy):
    def __init__(self, percent: float) -> None:
        # TODO: Store the percentage value and validate it's in the correct range
        pass

    # TODO: Implement the main calculation method that reduces the input by a percentage


class BulkItemDiscount(PricingStrategy):
    """If any single item's quantity >= threshold, apply a per-item discount for that SKU."""
    def __init__(self, sku: str, threshold: int, per_item_off: float) -> None:
        # TODO: Store the parameters needed to identify items and calculate reductions
        pass

    # TODO: Implement logic to iterate through items and apply reductions based on quantity thresholds


class CompositeStrategy(PricingStrategy):
    """Compose multiple strategies; apply in order."""
    def __init__(self, strategies: list[PricingStrategy]) -> None:
        # TODO: Store the collection of strategies to be applied sequentially
        pass

    # TODO: Implement method that applies each strategy in sequence, using the output of one as input to the next


class AIDiscount(PricingStrategy):
    """Heuristic, data-driven style discount.

    This simulates an "AI" strategy by using cart features to determine a
    percentage discount, capped by a configurable maximum. The heuristic is
    deterministic and safe to run offline while still demonstrating the
    Strategy pattern.
    """
    def __init__(self, max_percent: float = 20.0) -> None:
        assert 0 <= max_percent <= 100, "max_percent must be between 0 and 100"
        self.max_percent = max_percent

    def apply(self, subtotal: float, items: list[LineItem]) -> float:
        if subtotal <= 0:
            return 0.0

        total_quantity = sum(it.qty for it in items)
        unique_skus = len({it.sku for it in items})

        percent = 0.0
        # Subtotal driven component
        if subtotal >= 50:
            percent += 3.0
        if subtotal >= 100:
            percent += 4.0
        if subtotal >= 200:
            percent += 5.0

        # Basket size/variety components
        if total_quantity >= 5:
            percent += 2.0
        if total_quantity >= 10:
            percent += 3.0
        if unique_skus >= 3:
            percent += 2.0

        percent = min(percent, self.max_percent)
        discount = subtotal * (percent / 100.0)
        return round(max(subtotal - discount, 0.0), 2)


def compute_subtotal(items: list[LineItem]) -> float:
    return round(sum(it.unit_price * it.qty for it in items), 2)
