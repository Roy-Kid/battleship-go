"""Talk to the classroom server using the same operations."""
import argparse
from teaching.network import Connection
from teaching.lessons.day06.practice import training_fleet
from teaching.lessons.day09.scene import wait_for


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--name')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    session = Connection(args.host, args.port, args.name or input('Captain name: ').strip())
    try:
        wait_for(session, lambda state: state['phase'] == 'placement')
        session.ready(training_fleet())
        print('Fleet sent. Waiting for my turn...', flush=True)
        wait_for(session, lambda state: state['my_turn'])
        # EDIT B — Replace (0, 0) with (9, 9). Both partners use the same fleet.
        target = (0, 0)
        session.attack(*target)
        state = wait_for(session, lambda state: bool(state['shots']))
        print('Remote session')
        print('Target:', target, 'Report:', state['shots'])
        input('Wait for your partner to finish. Press Enter to leave. ')
    except (ValueError, RuntimeError) as error:
        parser.exit(1, f'{error}\n')
    except (EOFError, KeyboardInterrupt):
        pass
    finally:
        session.close()


if __name__ == '__main__':
    main()
