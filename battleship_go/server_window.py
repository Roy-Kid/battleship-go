"""Start and stop the original game server from a small desktop window."""
import threading

from battleship_go.gui.button import Button
from battleship_go.gui.label import Label
from battleship_go.window import Window


class GameServerWindow:
    def __init__(self, address, server_type):
        self.address = address
        self.server_type = server_type
        self.server = None
        self.thread = None
        self.window = Window((300, 300), 'Battleship - Game server')
        self.start = Button('Start', 45, 30, 90, 36)
        self.stop = Button('Stop', 165, 30, 90, 36)
        self.status = Label(25, 90, 'Server stopped')
        self.player_labels = [Label(25, 155 + i * 24, '') for i in range(2)]
        self.title = Label(25, 125, 'Connected players')

    def start_server(self):
        try:
            self.server = self.server_type(self.address)
        except OSError:
            self.status.change_text('Could not listen on this address.')
            return
        self.thread = threading.Thread(target=self.server.serve_forever,
                                       kwargs={'poll_interval': 0.05}, daemon=True)
        self.thread.start()
        host, port = self.server.server_address
        self.status.change_text(f'Address: {host}:{port}')

    def stop_server(self):
        if self.server is not None:
            self.server.shutdown()
            self.server.server_close()
            self.thread.join()
            self.server = None
            self.thread = None
            self.status.change_text('Server stopped')

    def frame(self, events):
        for event in events:
            if self.server is None and self.start.clicked(event):
                self.start_server()
            elif self.server is not None and self.stop.clicked(event):
                self.stop_server()
        screen = self.window.screen
        screen.fill((231, 231, 219))
        (self.start if self.server is None else self.stop).draw(screen)
        self.status.draw(screen)
        self.title.draw(screen)
        if self.server is not None:
            for label, name in zip(self.player_labels, self.server.player_names):
                label.change_text(name)
                label.draw(screen)

    def run(self):
        try:
            self.window.run(self.frame)
        finally:
            self.stop_server()
