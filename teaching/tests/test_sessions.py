"""Local and remote sessions expose the same board actions."""
import threading
import time
import unittest

from teaching.network import Connection
from teaching.server import GameServer
from teaching.session import LocalSession
from teaching.ship import Carrier, Cruiser, Scout


class SessionTests(unittest.TestCase):
    def wait_for(self, clients, condition):
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            for client in clients:
                client.tick()
            if condition():
                return
            time.sleep(0.005)
        self.fail(f'Session condition not met: {[(c.error, c.state) for c in clients]}')

    def test_same_actions_work_locally_and_remotely(self):
        with GameServer(('127.0.0.1', 0)) as server:
            thread = threading.Thread(target=server.serve_forever, args=(0.02,), daemon=True)
            thread.start()
            alice = Connection(*server.server_address, 'Alice')
            self.addCleanup(alice.close)
            self.wait_for((alice,), lambda: alice.state is not None)
            bob = Connection(*server.server_address, 'Bob')
            self.addCleanup(bob.close)
            local = LocalSession('Captain')
            fleet = [Carrier(0, 0), Cruiser(0, 1), Scout(0, 2)]
            clients = (alice, bob)
            try:
                self.wait_for(clients, lambda: all(c.state and c.state['phase'] == 'placement'
                                                  for c in clients))
                for client in (*clients, local):
                    self.assertTrue(client.ready(fleet))
                self.wait_for(clients, lambda: alice.state['my_turn'])
                for client in (alice, local):
                    self.assertTrue(client.attack(0, 0))
                self.wait_for(clients, lambda: bool(bob.state['incoming']))
                self.assertEqual(bob.state['incoming'], [[0, 0, {'kind': 'hit', 'ship': 'Carrier'}]])
                self.assertIsInstance(alice.state['fleet'][0], Carrier)
                self.assertEqual(type(alice.state['shots'][0]), type(local.state['shots'][0]))
                targets = [cell for ship in fleet for cell in ship.cells()]
                for index, target in enumerate(targets[1:]):
                    self.assertTrue(bob.attack(index, 9))
                    self.wait_for(clients, lambda: alice.state['my_turn'] and not bob.pending)
                    self.assertTrue(alice.attack(*target))
                    if target != targets[-1]:
                        self.wait_for(clients, lambda: bob.state['my_turn'] and not alice.pending)
                self.wait_for(clients, lambda: all(c.state['phase'] == 'finished' for c in clients))
                self.assertEqual(alice.state['me']['score'], 340)
                self.assertTrue(alice.rematch())
                self.wait_for(clients, lambda: bob.state['rematch_votes'] == 1)
                self.assertTrue(bob.rematch())
                self.wait_for(clients, lambda: all(c.state['round'] == 2 for c in clients))
                bob.close()
                self.wait_for((alice,), lambda: alice.state['phase'] == 'disconnected')
            finally:
                alice.close()
                bob.close()
                server.shutdown()
                thread.join()
