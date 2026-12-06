"""Talk to a local game through its interface."""
from teaching.session import LocalSession
from teaching.lessons.day06.practice import training_fleet
from teaching.lessons.day09.solution import Captain


def main():
    session = LocalSession('Gold')
    # EDIT A — Replace (0, 0) with (4, 1).
    target = (0, 0)
    report = Captain(session).deploy_and_fire(training_fleet(), target)
    print('Local session')
    print('Target:', target)
    print('Shot report:', report)
    print('My turn now:', session.state['my_turn'])


if __name__ == '__main__':
    main()
