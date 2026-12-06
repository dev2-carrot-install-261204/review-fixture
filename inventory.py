"""Pure arithmetic helpers for a synthetic inventory report."""


def available_items(received: int, dispatched: int) -> int:
    """Return available stock from nonnegative integer item counts."""
    if min(received, dispatched) < 0:
        raise ValueError("Item counts must be nonnegative")
    if dispatched > received:
        raise ValueError("Dispatched items cannot exceed received items")
    return received - dispatched


def reorder_quantity(available: int, target: int) -> int:
    """Return the nonnegative order quantity needed to reach the target."""
    if min(available, target) < 0:
        raise ValueError("Item counts must be nonnegative")
    return max(0, target - available)
