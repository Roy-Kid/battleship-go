"""The same orders work with either session."""


def lock_fleet(session, fleet):
    return session.ready(fleet)


def fire(session, x, y):
    return session.attack(x, y)
