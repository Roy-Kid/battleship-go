"""Day 9 · Give the same orders to a local or remote session."""
from teaching.lessons.day09.solution import Captain
from teaching.lesson import run
from teaching.lessons.day09.scene import configure, show


class PracticeCaptain(Captain):
    def deploy_and_fire(self, fleet, target):
        self.wait_for(lambda state: state['phase'] == 'placement')
        # TODO A: Submit the fleet and wait for your turn.
        # TODO B: Attack, wait for the shot report and return its result.
        raise NotImplementedError('TODO A: self.session.ready(fleet)')


if __name__ == '__main__':
    run(show, PracticeCaptain, Captain, configure=configure)
