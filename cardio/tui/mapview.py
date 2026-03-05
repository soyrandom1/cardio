from typing import Optional
from asciimatics.screen import Screen
from cardio.human_player import HumanPlayer
from .utils import show_screen_resolution, get_keycode, show_text, dPos
from ..run import Run
from ..locations.location import Location
from .constants import Color
from .agent_primitives import HumanStateWidget
from .tuibase import TUIBaseMixin
from .tutorial_view import TUITutorialView, TUTORIAL_PAGES


class TUIMapView(TUIBaseMixin):
    MAPTOPLEFT = dPos(20, 10)
    AGENTINFO = dPos(70, 2)
    GAMEINFO = dPos(70, 18)

    def __init__(self, run: Run, humanplayer: HumanPlayer, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.run = run
        self.humanstate = HumanStateWidget(self.screen, humanplayer, self.AGENTINFO)

    def dpos_from_location(self, loc: Location) -> dPos:
        # FIXME This is not nice bc it hardcodes all kinds of things that are flexible
        # in run.get_string.
        num_locations = self.run.nof_locations(loc.rung)
        if num_locations == 1:
            view_index = 1
        elif num_locations == 2:
            view_index = loc.index * 2
        else:
            view_index = loc.index
        height = 5
        return self.MAPTOPLEFT + (
            view_index * 9,
            (height - (loc.rung - self.run.current_rung)) * 6,
        )

    def redraw(self, cursor_pos: Optional[int] = None) -> None:
        self.screen.clear_buffer(0, 0, 0)

        # Draw map:
        for i, l in enumerate(self.run.get_string().split("\n")):
            show_text(self.screen, self.MAPTOPLEFT + (0, i), l, color=Color.GRAY)

        # Mark current location:
        current_loc = self.run.get_current_location()
        show_text(
            self.screen,
            self.dpos_from_location(current_loc) + (-2, 0),
            f"[ {current_loc.marker} ]",
            color=Color.YELLOW,
        )

        # Color all accessible locations:
        for loc in self.run.get_accessible_locations(5):
            show_text(
                self.screen,
                self.dpos_from_location(loc),
                f"{loc.marker}",
                color=Color.WHITE,
            )

        # Color the next possible locations including cursor position:
        for i, loc in enumerate(self.run.get_accessible_locations(1)):
            if i == cursor_pos:
                s = f"> {loc.marker} <"
                col = Color.MAGENTA
            else:
                s = f"  {loc.marker}"
                col = Color.BLUE
            show_text(self.screen, self.dpos_from_location(loc) - (2, 0), s, color=col)

        # Show more agent and other information:
        self.humanstate.show()
        show_text(self.screen, self.GAMEINFO, f"Rung: {self.run.current_rung}")
        show_text(
            self.screen,
            self.GAMEINFO + (0, 2),
            f"Seed: {self.run.base_seed}",
            color=Color.GRAY,
        )
        show_text(
            self.screen,
            self.GAMEINFO + (0, 4),
            "Press T for tutorial",
            color=Color.GRAY,
        )

        if self.debug:
            show_screen_resolution(self.screen)
        self.screen.refresh()

    def get_next_location(self) -> Location:
        possible_locations = self.run.get_accessible_locations(1)
        cursor = min(self.run.current_index, len(possible_locations) - 1)
        while True:
            self.redraw(cursor_pos=cursor)
            keycode = get_keycode(self.screen)
            if keycode in (Screen.KEY_UP, 13):
                break
            if keycode == Screen.KEY_LEFT:
                cursor = max(0, cursor - 1)
            elif keycode == Screen.KEY_RIGHT:
                cursor = min(len(possible_locations) - 1, cursor + 1)
            elif keycode in (ord("t"), ord("T")):
                self._show_tutorial()
        return possible_locations[cursor]

    def _show_tutorial(self) -> None:
        """Show the in-game tutorial."""
        self.screen.clear_buffer(0, 0, 0)
        tutorial = _InGameTutorial(self.screen)
        tutorial.run()

    def move_to(self, loc: Location) -> None:
        # QQ: Maybe scroll line-by-line when transitioning from one rung to the next?
        pass


class _InGameTutorial:
    """In-game tutorial that reuses the existing screen."""

    CONTENT_START = dPos(10, 8)
    TITLE_POS = dPos(10, 4)
    NAV_HINT_POS = dPos(10, 48)

    def __init__(self, screen: Screen):
        self.screen = screen
        self.current_page = 0
        self.total_pages = len(TUTORIAL_PAGES)

    def _draw_page(self, page) -> None:
        try:
            from asciimatics.constants import DOUBLE_LINE
        except ImportError:
            DOUBLE_LINE = 2
        from .utils import show_box

        self.screen.clear_buffer(0, 0, 0)

        title_text = f"  {page.title}  "
        show_box(
            self.screen,
            self.TITLE_POS - (2, 1),
            w=len(title_text) + 4,
            h=3,
            color=Color.CYAN,
            style=DOUBLE_LINE,
        )
        show_text(self.screen, self.TITLE_POS, title_text, color=Color.CYAN)

        for i, line in enumerate(page.content):
            show_text(self.screen, self.CONTENT_START + (0, i), line, color=Color.WHITE)

        for pos, text in page.diagrams:
            show_text(self.screen, pos, text, color=Color.YELLOW)

        page_indicator = f"Page {self.current_page + 1} / {self.total_pages}"
        nav_hint = "← Previous | Next → | ESC to return to map"
        show_text(self.screen, self.NAV_HINT_POS, page_indicator, color=Color.GRAY)
        show_text(self.screen, self.NAV_HINT_POS + (0, 1), nav_hint, color=Color.GRAY)

        progress_width = 40
        filled = int((self.current_page + 1) / self.total_pages * progress_width)
        progress_bar = "█" * filled + "░" * (progress_width - filled)
        show_text(self.screen, self.NAV_HINT_POS + (0, 3), f"[{progress_bar}]", color=Color.CYAN)

        self.screen.refresh()

    def run(self) -> None:
        while True:
            self._draw_page(TUTORIAL_PAGES[self.current_page])
            keycode = get_keycode(self.screen)

            if keycode is None:
                continue

            if keycode == Screen.KEY_ESCAPE:
                break
            elif keycode == Screen.KEY_RIGHT or keycode == ord(" ") or keycode == 13:
                if self.current_page < self.total_pages - 1:
                    self.current_page += 1
                else:
                    break
            elif keycode == Screen.KEY_LEFT:
                if self.current_page > 0:
                    self.current_page -= 1
            elif keycode == Screen.KEY_HOME:
                self.current_page = 0
            elif keycode == Screen.KEY_END:
                self.current_page = self.total_pages - 1
