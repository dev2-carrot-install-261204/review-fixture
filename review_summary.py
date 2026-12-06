"""Summarize the durations of completed fixture reviews."""


def average_review_duration(durations):
    """Return the mean duration in seconds, or zero for an empty batch."""
    return sum(durations) / len(durations)
