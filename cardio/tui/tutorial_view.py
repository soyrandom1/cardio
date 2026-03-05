"""Tutorial View - A comprehensive walkthrough of the game mechanics."""

from typing import List, Tuple
from asciimatics.screen import Screen
try:
    from asciimatics.constants import SINGLE_LINE, DOUBLE_LINE
except ImportError:
    SINGLE_LINE = 1
    DOUBLE_LINE = 2
from .utils import dPos, show_text, show_box, get_keycode, wait_for_any_key
from .constants import Color, BOX_WIDTH, BOX_HEIGHT
from .tuibase import TUIBaseMixin


class TutorialPage:
    """A single page in the tutorial."""

    def __init__(self, title: str, content: List[str], diagrams: List[Tuple[dPos, str]] = None):
        self.title = title
        self.content = content
        self.diagrams = diagrams or []


TUTORIAL_PAGES = [
    # Page 1: Welcome
    TutorialPage(
        title="Welcome to Cardio!",
        content=[
            "Cardio is a roguelike deck-building card game inspired by Inscryption.",
            "",
            "In each run, you'll navigate a map, fight enemies, and upgrade your cards.",
            "Your goal is to survive as long as possible and collect gems!",
            "",
            "This tutorial will teach you:",
            "  • Card basics (power, health, costs)",
            "  • The combat system",
            "  • Map navigation",
            "  • Location types",
            "  • Skills and special abilities",
            "",
            "",
            "Press any key to continue, ESC to exit tutorial...",
        ],
    ),
    # Page 2: Card Anatomy
    TutorialPage(
        title="Card Anatomy",
        content=[
            "Each card has these attributes:",
            "",
            "  ┌──────────────────┐",
            "  │ Card Name        │   Name: The card's identity",
            "  │ 💪💪💪           │   Power (💪): Damage dealt when attacking",
            "  │ 💓💓💓💓💓       │   Health (💓): How much damage it can take",
            "  │ 🦔🔰             │   Skills: Special abilities (icons)",
            "  │ 2  1   🔥🔥      │   Fire cost (🔥): Cards to sacrifice",
            "  └──────────────────┘   Spirit cost (👻): Spirits needed",
            "",
            "Bottom left shows what the card provides when sacrificed:",
            "  • Fire value (🔥): How much fire this card gives when sacrificed",
            "  • Spirit value (👻): Spirits gained when this card dies",
            "",
            "Most cards provide 1🔥 and 1👻 by default.",
        ],
    ),
    # Page 3: Card Costs
    TutorialPage(
        title="Playing Cards - Costs",
        content=[
            "To play a card, you must pay its cost:",
            "",
            "🔥 FIRE COST:",
            "  • Sacrifice cards on the field to generate fire",
            "  • Each sacrificed card provides fire (usually 1🔥)",
            "  • Sacrificed cards go to your discard pile",
            "",
            "👻 SPIRIT COST:",
            "  • Spend spirits from your spirit pool",
            "  • Spirits are gained when your cards die (usually 1👻 each)",
            "  • You start each fight with 3 spirits",
            "",
            "HAMSTER CARDS:",
            "  • Free cards (0 cost) from the hamster deck",
            "  • Weak (0 power, 1 health) but useful for sacrificing",
            "  • Draw from the right deck pile during your turn",
            "",
            "Cards with 0 cost can be played for free!",
        ],
    ),
    # Page 4: Fight Grid
    TutorialPage(
        title="The Battle Grid",
        content=[
            "Fights take place on a 4-column grid:",
            "",
            "  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐  ← Computer Prep Line",
            "  │     │ │     │ │     │ │     │    (cards wait here)",
            "  └─────┘ └─────┘ └─────┘ └─────┘",
            "  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐  ← Computer Line",
            "  │Enemy│ │Enemy│ │     │ │Enemy│    (active enemy cards)",
            "  └─────┘ └─────┘ └─────┘ └─────┘",
            "  ═══════════════════════════════════  BATTLE LINE",
            "  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐  ← Human Line",
            "  │ You │ │ You │ │     │ │ You │    (your active cards)",
            "  └─────┘ └─────┘ └─────┘ └─────┘",
            "",
            "Cards in the same column face each other!",
            "Empty slots mean attacks go directly to the player!",
        ],
    ),
    # Page 5: Combat Flow
    TutorialPage(
        title="Combat Flow",
        content=[
            "Each round follows this sequence:",
            "",
            "1. COMPUTER PLAYS CARDS",
            "   • Enemy cards appear in prep line or directly in battle",
            "",
            "2. YOU DRAW A CARD",
            "   • Choose from your draw deck (left) or hamster deck (right)",
            "",
            "3. YOU PLAY CARDS",
            "   • Select cards from hand, pay costs, place on grid",
            "   • Press 'C' when done to end your turn",
            "",
            "4. COMBAT RESOLVES (Line by line)",
            "   • Your cards attack first (left to right)",
            "   • Computer cards in battle line attack",
            "   • Computer prep line cards move down",
            "",
            "Cards attack the opposing card, or the player if no card blocks!",
        ],
    ),
    # Page 6: Damage System
    TutorialPage(
        title="Damage & Victory",
        content=[
            "Damage is tracked on health bars for both players:",
            "",
            "  Computer Health:  █ █ █ █ █        (5 bars = full)",
            "  Your Health:      █ █ █ █ █",
            "",
            "When a card attacks an unblocked column:",
            "  • Damage goes directly to that player",
            "  • Health bars decrease",
            "",
            "VICTORY: Deal 5 more total damage than the computer",
            "  • Surplus damage becomes 💎 gems!",
            "",
            "DEFEAT: Take 5 more total damage than the computer",
            "  • You lose 1 life (💓)",
            "  • With 0 lives, the run ends",
            "",
            "⚠️ DEADLOCK: If nothing changes for 10 rounds, you lose!",
        ],
    ),
    # Page 7: Fight Controls
    TutorialPage(
        title="Fight Controls",
        content=[
            "During fights, use these controls:",
            "",
            "DRAWING CARDS:",
            "  ← →     Select between draw deck and hamster deck",
            "  ↑/Enter Confirm deck selection",
            "",
            "PLAYING CARDS:",
            "  ← →     Move cursor in your hand",
            "  ↑/Enter Select card to play",
            "  ← →     Move cursor on grid to choose placement",
            "  ↓/Enter Mark cards for sacrifice (if fire cost)",
            "  ↓/Enter Pick placement slot (when ready)",
            "  ESC     Cancel card placement",
            "",
            "  C       End your turn and start combat",
            "",
            "GENERAL:",
            "  $       Hard quit the game at any time",
        ],
    ),
    # Page 8: Skills Part 1
    TutorialPage(
        title="Skills (Part 1)",
        content=[
            "Cards can have special skills shown as icons:",
            "",
            "COMBAT SKILLS:",
            "  💀 Instant Death  - Instantly kills any card it damages",
            "  🍀 Lucky Strike   - 50% to kill enemy OR yourself instantly!",
            "  🦔 Spines         - Deals 1 damage back to attackers",
            "  🔰 Shield         - Blocks 1 damage per turn",
            "  🩹 Regenerate     - Heals 1 health at end of each round",
            "  🤕 Weakness       - Deals 1 less damage when attacking",
            "",
            "POSITIONING SKILLS:",
            "  🪁 Soaring        - Ignores blockers, attacks player directly",
            "  🚀 Air Defense    - Can block Soaring attacks",
            "  🐩 Underdog       - +1 power against stronger opponents",
        ],
    ),
    # Page 9: Skills Part 2
    TutorialPage(
        title="Skills (Part 2)",
        content=[
            "UTILITY SKILLS:",
            "",
            "  🐭 Fertility      - Creates a copy in your hand when played",
            "                     (Only for human player)",
            "",
            "  🧺 Packrat        - Draw an extra card when played",
            "                     (Only for human player)",
            "",
            "",
            "SKILL INTERACTIONS:",
            "  • Lucky Strike takes precedence over Instant Death",
            "  • Soaring cards are blocked by Air Defense",
            "  • Shield absorbs damage before health is reduced",
            "  • Regenerate cannot heal above original health",
            "  • 0-power cards don't attack (no Instant Death/Lucky Strike)",
        ],
    ),
    # Page 10: Map Navigation
    TutorialPage(
        title="The Map",
        content=[
            "Between fights, you navigate a branching map:",
            "",
            "           UPU     FFF     SL⚀          ← Possible destinations",
            "            ╲      │      ╱",
            "             ╲     │     ╱",
            "              ╲    │    ╱",
            "            [ FFF ]                     ← Current location",
            "              ╱    │    ╲",
            "             ╱     │     ╲",
            "            ╱      │      ╲",
            "           ___    FFF     UHU           ← Previous locations",
            "",
            "NAVIGATION:",
            "  ← →     Select next location",
            "  ↑/Enter Confirm and move to location",
            "",
            "You can only move forward (up) on the map!",
        ],
    ),
    # Page 11: Location Types
    TutorialPage(
        title="Location Types",
        content=[
            "Different markers indicate different locations:",
            "",
            "  FFF  - FIGHT",
            "         Battle against computer opponents",
            "",
            "  ___  - EMPTY",
            "         Nothing happens, safe passage",
            "",
            "  UPU  - POWER UPGRADE",
            "         Increase a card's power by 1",
            "",
            "  UHU  - HEALTH UPGRADE",
            "         Increase a card's health by 1",
            "",
            "  UP*  - MULTI POWER UPGRADE (Risky!)",
            "         Multiple upgrades but may destroy the card!",
            "",
            "  UH*  - MULTI HEALTH UPGRADE (Risky!)",
            "         Multiple upgrades but may destroy the card!",
        ],
    ),
    # Page 12: More Locations
    TutorialPage(
        title="More Location Types",
        content=[
            "  SL⚀  - SKILL LOTTERY",
            "         Add a random skill to a card",
            "         ⚠️ If card has skills, might LOSE one instead!",
            "",
            "  S→→  - SKILL TRANSFER",
            "         Move a skill from one card to another",
            "         Source card is destroyed if it only had one skill",
            "",
            "",
            "STRATEGY TIPS:",
            "  • Balance fighting with upgrades",
            "  • Risky upgrades (UP*, UH*) are high reward but dangerous",
            "  • Skill lottery gets riskier with more skills",
            "  • Plan your path - you can see several rungs ahead!",
        ],
    ),
    # Page 13: Resources
    TutorialPage(
        title="Your Resources",
        content=[
            "Track these resources during your run:",
            "",
            "  💓 LIVES",
            "     • Start with 2 lives",
            "     • Lose 1 life when defeated in combat",
            "     • Run ends when lives reach 0",
            "",
            "  💎 GEMS",
            "     • Earned by winning fights with surplus damage",
            "     • Can be used at special locations (coming soon)",
            "",
            "  👻 SPIRITS",
            "     • Used to play spirit-cost cards",
            "     • Gained when your cards die",
            "     • Reset to 3 at start of each fight",
            "",
            "  📦 DECK",
            "     • 6 cards selected from your collection each run",
            "     • Upgraded cards stay improved between runs!",
        ],
    ),
    # Page 14: Strategy Tips
    TutorialPage(
        title="Strategy Tips",
        content=[
            "DECK BUILDING:",
            "  • Balance low and high cost cards",
            "  • Include some 0-cost cards for quick plays",
            "  • Cards with Fertility create value over time",
            "",
            "COMBAT:",
            "  • Block enemy cards in important columns",
            "  • Use Soaring to bypass tough blockers",
            "  • Sacrifice strategically - don't waste strong cards",
            "  • Save spirits for powerful spirit-cost cards",
            "",
            "MAP NAVIGATION:",
            "  • Fights give gems but risk lives",
            "  • Upgrade locations strengthen your deck",
            "  • Empty locations are safe but give nothing",
            "",
            "RISK MANAGEMENT:",
            "  • Know when to take risky upgrades",
            "  • Keep at least 2 lives before tough fights",
        ],
    ),
    # Page 15: Quick Reference
    TutorialPage(
        title="Quick Reference",
        content=[
            "CONTROLS SUMMARY:",
            "  Arrows    Navigate / Select",
            "  Enter     Confirm selection",
            "  ESC       Cancel / Go back",
            "  C         End turn (in fights)",
            "  $         Quit game",
            "",
            "CARD STATS:",
            "  💪 Power    → Damage dealt        🔥 Fire cost",
            "  💓 Health   → Damage absorbed     👻 Spirit cost",
            "",
            "COMMON SKILLS:",
            "  💀 Instant Death   🦔 Spines      🐭 Fertility",
            "  🍀 Lucky Strike    🔰 Shield      🧺 Packrat",
            "  🪁 Soaring         🩹 Regenerate  🐩 Underdog",
            "  🚀 Air Defense     🤕 Weakness",
            "",
            "Good luck and have fun! 🎮",
        ],
    ),
]


class TUITutorialView(TUIBaseMixin):
    """Tutorial screen that walks the player through game mechanics."""

    CONTENT_START = dPos(10, 8)
    TITLE_POS = dPos(10, 4)
    NAV_HINT_POS = dPos(10, 48)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.current_page = 0
        self.total_pages = len(TUTORIAL_PAGES)

    def _draw_page(self, page: TutorialPage) -> None:
        self.screen.clear_buffer(0, 0, 0)

        # Draw title with box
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

        # Draw content
        for i, line in enumerate(page.content):
            show_text(self.screen, self.CONTENT_START + (0, i), line, color=Color.WHITE)

        # Draw any diagrams
        for pos, text in page.diagrams:
            show_text(self.screen, pos, text, color=Color.YELLOW)

        # Draw navigation hint
        page_indicator = f"Page {self.current_page + 1} / {self.total_pages}"
        nav_hint = "← Previous | Next → | ESC to exit"
        show_text(self.screen, self.NAV_HINT_POS, page_indicator, color=Color.GRAY)
        show_text(self.screen, self.NAV_HINT_POS + (0, 1), nav_hint, color=Color.GRAY)

        # Draw progress bar
        progress_width = 40
        filled = int((self.current_page + 1) / self.total_pages * progress_width)
        progress_bar = "█" * filled + "░" * (progress_width - filled)
        show_text(self.screen, self.NAV_HINT_POS + (0, 3), f"[{progress_bar}]", color=Color.CYAN)

        self.screen.refresh()

    def run(self) -> None:
        """Run the tutorial, allowing navigation through pages."""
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
                    break  # Exit on last page
            elif keycode == Screen.KEY_LEFT:
                if self.current_page > 0:
                    self.current_page -= 1
            elif keycode == Screen.KEY_HOME:
                self.current_page = 0
            elif keycode == Screen.KEY_END:
                self.current_page = self.total_pages - 1


def show_tutorial() -> None:
    """Standalone function to show the tutorial."""
    tutorial = TUITutorialView()
    tutorial.run()
    tutorial.close()
