import mpv
from enum import Enum
from rich.text import Text

from textual import on
from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Input, Label, RadioButton, RadioSet


class RadioChannelStreams(Enum):
    NTS_1 = "https://stream-relay-geo.ntslive.net/stream"
    NTS_2 = "https://stream-relay-geo.ntslive.net/stream2"
    NTS_OTAKU = "https://stream-relay-geo.ntslive.net/mixtape36"
    NTS_4_TO_THE_FLOOR = "https://stream-relay-geo.ntslive.net/mixtape5"
    NTS_LABYRINTH = "https://stream-relay-geo.ntslive.net/mixtape31"
    NTS_SLOW_FOCUS = "https://stream-relay-geo.ntslive.net/mixtape"
    SUB_FM = "https://subfm.radioca.st/live"
    DO_YOU = "https://doyouworld.out.airtime.pro/doyouworld_a"
    RINSE_FM = "https://admin.stream.rinse.fm/proxy/rinse_uk/stream"

class RadioChoicesApp(App[None]):

    player = mpv.MPV(ytdl=True)
    _player_playing = False
    _currently_playing = None

    CSS_PATH = "radio_button.tcss"
    BINDINGS = [
            ("p", "pause", "Pause player"),
            ]

    def compose(self) -> ComposeResult:
        with Horizontal():
            with RadioSet():
                yield RadioButton("NTS 1", id="NTS_1")
                yield RadioButton("NTS 2", id="NTS_2")
                yield RadioButton("NTS Otaku", id="NTS_OTAKU")
                yield RadioButton("NTS 4 to the Floor", id="NTS_4_TO_THE_FLOOR")
                yield RadioButton("NTS Labyrinth", id="NTS_LABYRINTH")
                yield RadioButton("NTS Slow Focus", id="NTS_SLOW_FOCUS")
                yield RadioButton("Sub FM", id="SUB_FM")
                yield RadioButton("Do You World", id="DO_YOU")
                yield RadioButton("Rinse FM", id="RINSE_FM")
        with Horizontal():
            yield Input(placeholder="First Name")
            yield Label(id="pressed")

    def on_mount(self) -> None:
        self.query_one(RadioSet).focus()

    def action_pause(self) -> None:
        if self._player_playing == True:
            self.player.pause = not self.player.pause
            self._player_playing = False
        else:
#            self.player.play(self._currently_playing)
            self.player.pause = not self.player.pause
            self._player_playing = True

    def on_radio_set_changed(self, event: RadioSet.Changed) -> None:
        self.query_one("#pressed", Label).update(
            f"Pressed button label: {self.player.properties['stream-pos']}"
        )
        stream_url = RadioChannelStreams[event.pressed.id].value
        if self._player_playing == False:
            self._player_playing = True
            self.player.play(stream_url)
            self._currently_playing = stream_url
            return self._currently_playing
        else:
            self.player.stop()
            self.player.play(stream_url)

    @on(Input.Submitted)
    def on_input_submitted(self, event: Input.Submitted) -> None:
        stream_url = event.value
        if self._player_playing == False:
            self._player_playing = True
            self.player.play(stream_url)
            self._currently_playing = stream_url
            return self._currently_playing
        else:
            self.player.stop()
            self.player.play(stream_url)

if __name__ == "__main__":
    RadioChoicesApp().run()
