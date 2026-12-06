"""Exercise a real two-player room through the public client API."""
import time
import threading
import unittest

from battleship_go.board import Board
from battleship_go.network import Connection
from battleship_go.server import GameServer
from battleship_go.ship import FLEET, Ship


class GameTests(unittest.TestCase):
    def test_board_checks_geometry_and_keeps_the_previous_placement(self):
        cruiser = FLEET['Cruiser'](4, 4)
        board = Board()
        self.assertTrue(board.place(cruiser))
        cruiser.move_to(18, 4)
        self.assertFalse(board.place(cruiser))
        self.assertEqual(board.ships[0].x, 4)
        ship = Ship('Practice', 0, 0, 2, 3)
        ship.rotate()
        self.assertEqual(ship.cells(), {(x, y) for x in range(2) for y in range(3)})

    def wait_for(self, clients, condition):
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            for client in clients:
                client.tick()
            if condition():
                return
            time.sleep(0.005)
        self.fail(f'Snapshots did not match: {[(c.error, c.state) for c in clients]}')

    def test_two_clients_finish_rematch_and_reconnect_after_restart(self):
        with GameServer(('127.0.0.1', 0)) as server:
            thread = threading.Thread(target=server.serve_forever, args=(0.02,), daemon=True)
            thread.start()
            alice = Connection(*server.server_address, 'Alice')
            self.addCleanup(alice.close)
            self.wait_for((alice,), lambda: alice.state is not None)
            bob = Connection(*server.server_address, 'Bob')
            self.addCleanup(bob.close)
            clients = (alice, bob)
            try:
                self.wait_for(clients, lambda: all(c.state and c.state['phase'] == 'placement'
                                                  for c in clients))
                fleet = [ship_type(0, y) for y, ship_type in enumerate(FLEET.values())]
                for client in clients:
                    self.assertTrue(client.ready(fleet))
                self.wait_for(clients, lambda: alice.state['my_turn'] and bob.state['phase'] == 'battle')
                self.assertEqual(len(alice.state['fleet']), 5)
                self.assertNotIn('enemy_fleet', alice.state)
                self.assertTrue(bob.attack(0, 0))
                self.wait_for(clients, lambda: bool(bob.error))
                self.assertTrue(alice.state['my_turn'])
                targets = sorted(cell for ship in fleet for cell in ship.cells())
                misses = [(x, y) for y in range(10, 20) for x in range(20)]
                for index, cell in enumerate(targets):
                    self.assertTrue(alice.attack(*cell))
                    if index == len(targets) - 1:
                        break
                    self.wait_for(clients, lambda: bob.state['my_turn'] and not alice.pending)
                    if index == 1:
                        self.assertTrue(bob.attack(*misses[0]))
                        self.wait_for(clients, lambda: 'already' in bob.error)
                        self.assertTrue(bob.state['my_turn'])
                    self.assertTrue(bob.attack(*misses[index]))
                    self.wait_for(clients, lambda: alice.state['my_turn'] and not bob.pending)
                self.wait_for(clients, lambda: all(c.state['phase'] == 'finished' for c in clients))
                self.assertEqual(alice.state['winner'], 'Alice')
                self.assertEqual(sum(shot['kind'] == 'sunk' for shot in bob.state['incoming']), 5)
                self.assertTrue(bob.rematch())
                self.wait_for(clients, lambda: all(c.state['round'] == 2 for c in clients))
                self.assertEqual(alice.state['shots'], [])
                bob.close()
                self.wait_for((alice,), lambda: alice.state['phase'] == 'disconnected')
            finally:
                address = server.server_address
                server.shutdown()
                thread.join()
        self.wait_for((alice,), lambda: alice.fatal)
        with GameServer(address):
            pass
