import time


class Captain:
    def __init__(self, session):
        self.session = session

    def wait_for(self, condition, seconds=60):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            self.session.tick()
            state = self.session.state
            if self.session.fatal or self.session.error or (state and state['phase'] == 'disconnected'):
                raise RuntimeError(self.session.error or 'The other captain disconnected.')
            if state and condition(state):
                return state
            time.sleep(0.05)
        raise RuntimeError('Timed out waiting for the other captain.')

    def deploy_and_fire(self, fleet, target):
        self.wait_for(lambda state: state['phase'] == 'placement')
        if not self.session.ready(fleet):
            raise RuntimeError('The fleet was not submitted.')
        self.wait_for(lambda state: state['my_turn'])
        if not self.session.attack(*target):
            raise RuntimeError('The shot was not submitted.')
        state = self.wait_for(lambda state: bool(state['shots']))
        return state['shots'][0][2]
