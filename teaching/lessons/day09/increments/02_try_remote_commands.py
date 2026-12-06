"""Talk to the classroom server using the same operations."""
import argparse
from teaching.network import Connection
from teaching.lessons.day06.practice import training_fleet
from teaching.lessons.day09.solution import Captain


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--name')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    session = Connection(args.host, args.port, args.name or input('Captain name: ').strip())
    try:
        # EDIT B — Replace (0, 0) with (9, 9). Both partners use the same fleet.
        target = (0, 0)
        report = Captain(session).deploy_and_fire(training_fleet(), target)
        print('Remote session')
        print('Target:', target, 'Report:', report)
        input('Wait for your partner to finish. Press Enter to leave. ')
    except (ValueError, RuntimeError) as error:
        parser.exit(1, f'{error}\n')
    except (EOFError, KeyboardInterrupt):
        pass
    finally:
        session.close()


if __name__ == '__main__':
    main()
