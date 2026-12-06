"""The connection form and lobby."""
from battleship_go.gui.button import Button
from battleship_go.gui.card import Card
from battleship_go.gui.label import Label
from battleship_go.gui.text_input import Input


class Intro:
    def __init__(self):
        self.card = Card(pos_x=100, pos_y=140, width=300, height=300)
        self.title = Label(190, 80, 'Battleship', font_size=20)
        self.status = Label(145, 163, 'Connect to a server')
        self.fields = [Input(230, y, width=120) for y in (210, 257, 300)]
        self.labels = [Label(150, y, name) for y, name in (
            (212, 'Username:'), (259, 'Host:'), (302, 'Port:'),
        )]
        self.start = Button('Start game', 187, 360, 120, 40)

    def handle(self, event):
        for field in self.fields:
            field.handle_input_events(event)
        if self.start.clicked(event):
            name, host, port_text = (field.get_text().strip() for field in self.fields)
            try:
                port = int(port_text or '65432')
                if not 1 <= port <= 65535:
                    raise ValueError
            except ValueError:
                self.status.change_text('Enter a port from 1 to 65535.')
                return None
            if not 1 <= len(name) <= 16:
                self.status.change_text('Enter a name of 1 to 16 characters.')
                return None
            return host or '127.0.0.1', port, name
        return None

    def draw(self, screen, connecting):
        for item in (self.title, self.card, self.status, *self.labels, *self.fields):
            item.draw(screen)
        if not connecting:
            self.start.draw(screen)
