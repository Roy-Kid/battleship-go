"""Day 6 · Find the next player in a two-player match."""
from teaching.lessons.day06.scene import show
from teaching.lesson import run
from teaching.match import Match


class PracticeMatch(Match):
    def next_player(self, identity):
        # TODO A: Loop through self.player_ids.
        # TODO B: Return the other identity, or None if there is no other player.
        raise NotImplementedError('TODO A: Return the other player when present.')


if __name__ == '__main__':
    run(show, PracticeMatch, Match)
