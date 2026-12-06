import unittest

from teaching.lessons.day01.solution import ShipSprite
from teaching.lessons.day02.harbor import Harbor
from teaching.lessons.day08.solution import Shot
from teaching.ship import Cruiser, Scout


class LessonObjectTests(unittest.TestCase):
    def test_orders_change_only_the_receiving_sprite(self):
        first, second = ShipSprite(2, 3), ShipSprite(4, 5)
        first.move(1, -2)
        first.rotate()
        self.assertEqual((first.x, first.y, first.angle), (3, 1, 90))
        self.assertEqual((second.x, second.y, second.angle), (4, 5, 0))

    def test_rejected_move_leaves_the_selected_ship_where_it_was(self):
        harbor = Harbor(Scout(2, 3), Cruiser(5, 6, vertical=True))
        harbor.click(5, 6)
        self.assertEqual(harbor.board.ships[0].cells(), [(2, 3), (3, 3)])
        harbor.key('r')
        self.assertEqual(harbor.board.ships[0].cells(), [(2, 3), (2, 4)])

    def test_radio_round_trip_reconstructs_an_independent_shot(self):
        sent = Shot('Alice', 3, 4)
        received = Shot.from_json(sent.to_json())
        self.assertEqual(sent, received)
        self.assertIsNot(sent, received)
