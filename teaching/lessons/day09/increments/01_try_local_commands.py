"""Talk to a local game through its interface."""
from teaching.session import LocalSession
from teaching.lessons.day06.practice import training_fleet


def main():
    session = LocalSession('Gold')
    session.ready(training_fleet())
    # EDIT A — Replace (0, 0) with (4, 1).
    target = (0, 0)
    session.attack(*target)
    print('Local session')
    print('Target:', target)
    print('Shot report:', session.state['shots'])
    print('My turn now:', session.state['my_turn'])


if __name__ == '__main__':
    main()
