"""Check that only the accepted shot was counted."""


def check_count(actual):
    assert actual == 1, f'Expected 1 shot, got {actual}'
