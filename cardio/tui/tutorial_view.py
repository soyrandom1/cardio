from typing import List
from asciimatics.screen import Screen
from .tuibase import TUIBaseMixin
from .utils import dPos, show_text, get_keycode
from .constants import Color


class TutorialPage:
    def __init__(self, title: str, content: List[str]):
        self.title = title
        self.content = content


TUTORIAL_PAGES = [
    TutorialPage(
        "Welcome to Cardio!",
        [
            "Cardio is a roguelike deck-building card game.",
            "",
            "Your goal is to defeat the computer opponent in card battles",
            "by dealing damage and reducing their health to zero.",
            "",
            "Each run you'll travel through a map, visiting locations,",
            "upgrading your cards, and fighting enemies.",
            "",
            "If you lose all your lives, the run ends.",
            "But your card collection persists for future runs!",
            "",
            "",
            "Press LEFT/RIGHT to navigate pages, ESC to exit tutorial.",
        ],
    ),
    TutorialPage(
        "Card Anatomy",
        [
            "Each card has the following attributes:",
            "",
            "  ┌──────────────────┐",
            "  │ Card Name        │",
            "  │ 💪💪💪           │  ← Power (attack damage)",
            "  │ 💓💓💓💓💓       │  ← Health (hit points)",
            "  │ 🦔🔰             │  ← Skills (special abilities)",
            "  │ 1 1    🔥🔥      │",
            "  └──────────────────┘",
            "     ↑        ↑",
            "   Fire/     Cost to play",
            "   Spirits   (fire needed)",
            "   produced",
            "",
            "When a card dies, it produces spirits (👻).",
            "When sacrificed, it produces fire (🔥).",
        ],
    ),
    TutorialPage(
        "Card Costs",
        [
            "To play a card, you must pay its cost:",
            "",
            "🔥 Fire Cost:",
            "  - Sacrifice cards already on the battlefield",
            "  - Each sacrificed card gives you fire equal to its 'has_fire' value",
            "  - Most cards give 1 fire when sacrificed",
            "",
            "👻 Spirit Cost:",
            "  - Spend spirits you've accumulated",
            "  - Spirits are gained when your cards die",
            "  - Each dead card gives spirits equal to its 'has_spirits' value",
            "",
            "Cards with 0 cost can be played for free!",
            "Use Hamster cards (from the hamster deck) as sacrifice fodder.",
        ],
    ),
    TutorialPage(
        "The Fight Grid",
        [
            "The battlefield is a grid with 3 rows:",
            "",
            "  Line 0: Computer's PREP line (cards wait here)",
            "  Line 1: Computer's ATTACK line (cards attack from here)",
            "  Line 2: YOUR line (your cards go here)",
            "",
            "Cards attack the card directly in front of them.",
            "If no card is in front, they attack the opponent directly!",
            "",
            "Attack order: Your cards (line 2) attack first,",
            "then computer's attack line (1), then prep line moves down.",
            "",
            "Computer cards appear in prep line first,",
            "then move to attack line next round.",
        ],
    ),
    TutorialPage(
        "Combat Mechanics",
        [
            "Each round:",
            "",
            "1. Computer plays new cards to the prep line",
            "2. You draw a card from draw deck OR hamster deck",
            "3. You play cards from your hand (optional)",
            "4. Combat phase:",
            "   - Your cards attack (line 2)",
            "   - Computer's cards attack (line 1)",
            "   - Computer's prep cards try to move down (line 0 → 1)",
            "",
            "Damage dealt to opponent fills their damage bar.",
            "First to reach 5 damage loses!",
            "",
            "Press 'C' to end your turn and start combat.",
        ],
    ),
    TutorialPage(
        "Card Skills (Part 1)",
        [
            "💀 Instant Death - Kills any card it damages instantly",
            "",
            "🐭 Fertility - Creates a copy in your hand when played",
            "",
            "🪁 Soaring - Ignores blockers, attacks opponent directly",
            "",
            "🦔 Spines - Attacker takes 1 damage after attacking this",
            "",
            "🚀 Air Defense - Can block Soaring cards",
            "",
            "🔰 Shield - Absorbs 1 damage per turn",
        ],
    ),
    TutorialPage(
        "Card Skills (Part 2)",
        [
            "🐩 Underdog - +1 power when facing stronger opponent",
            "",
            "🧺 Packrat - Draw a card when played",
            "",
            "🍀 Lucky Strike - 50% chance to instant kill,",
            "                 50% chance to kill yourself!",
            "",
            "🩹 Regenerate - Heals 1 health at end of each round",
            "",
            "🤕 Weakness - Deals 1 less damage when attacking",
        ],
    ),
    TutorialPage(
        "The Map",
        [
            "Between fights, you navigate a map of locations:",
            "",
            "  ⚔️  FGT - Fight location (battle an enemy)",
            "",
            "  💪 P+1 - Power upgrader (+1 power to a card)",
            "  💓 H+1 - Health upgrader (+1 health to a card)",
            "  💪 P++ - Multi power upgrade (+1 to multiple cards)",
            "  💓 H++ - Multi health upgrade (+1 to multiple cards)",
            "",
            "  🎰 SKL - Skill lottery (win a random skill)",
            "  🔄 TRF - Skill transfer (move skill between cards)",
            "",
            "  ⬜ ___ - Empty location (nothing happens)",
            "",
            "Choose your path wisely! Not all paths lead everywhere.",
        ],
    ),
    TutorialPage(
        "Controls",
        [
            "Navigation:",
            "  ← → ↑ ↓  Arrow keys to move cursor",
            "  Enter    Select / Confirm",
            "  Esc      Cancel / Go back",
            "",
            "In Fights:",
            "  ← →      Select card in hand",
            "  ↑/Enter  Play selected card",
            "  ← →      Choose slot on grid",
            "  ↓/Enter  Confirm placement (or select sacrifice)",
            "  Esc      Cancel card placement",
            "  C        End turn, start combat round",
            "",
            "Special:",
            "  $        Hard quit (exit game immediately)",
        ],
    ),
    TutorialPage(
        "Player Stats",
        [
            "Your stats shown during fights:",
            "",
            "💓 Lives - Lose a fight = lose a life. 0 lives = run over!",
            "",
            "💎 Gems - Earned by dealing surplus damage in fights.",
            "          Can be spent at certain locations.",
            "",
            "👻 Spirits - Resource for playing spirit-cost cards.",
            "            Starts at 3, gained when your cards die.",
            "",
            "Your deck persists between runs!",
            "Upgrade cards to build a powerful collection.",
        ],
    ),
    TutorialPage(
        "Winning Tips",
        [
            "🎯 Strategy Tips:",
            "",
            "• Balance your deck with free (0-cost) and powerful cards",
            "• Use Hamster cards as sacrifice fodder for expensive cards",
            "• Position cards to block strong enemy attacks",
            "• Skills like Soaring can deal damage past blockers",
            "• Save spirits for emergency plays",
            "• Upgrade your best cards between fights",
            "",
            "• Fertility cards are very powerful - they multiply!",
            "• Instant Death can take down any threat",
            "• Shield + high health = very tanky cards",
            "",
            "Good luck and have fun! 🎮",
        ],
    ),
]


class TUITutorialView(TUIBaseMixin):
    def __init__(self, *args, **kwargs):
        kwargs["description"] = None
        super().__init__(*args, **kwargs)
        self.current_page = 0

    def draw_page(self):
        self.screen.clear_buffer(0, 0, 0)
        page = TUTORIAL_PAGES[self.current_page]

        # Title
        title_pos = dPos(self.screen.width // 2 - len(page.title) // 2, 2)
        show_text(self.screen, title_pos, f"═══ {page.title} ═══", color=Color.YELLOW)

        # Content
        content_start = dPos(10, 6)
        for i, line in enumerate(page.content):
            show_text(self.screen, content_start + (0, i), line, color=Color.WHITE)

        # Page indicator
        page_text = f"Page {self.current_page + 1} / {len(TUTORIAL_PAGES)}"
        page_pos = dPos(self.screen.width // 2 - len(page_text) // 2, self.screen.height - 4)
        show_text(self.screen, page_pos, page_text, color=Color.GRAY)

        # Navigation help
        nav_text = "← Previous | → Next | ESC Exit"
        nav_pos = dPos(self.screen.width // 2 - len(nav_text) // 2, self.screen.height - 2)
        show_text(self.screen, nav_pos, nav_text, color=Color.CYAN)

        self.screen.refresh()

    def run(self):
        while True:
            self.draw_page()
            keycode = get_keycode(self.screen)
            if keycode is None:
                continue
            if keycode == Screen.KEY_LEFT:
                self.current_page = max(0, self.current_page - 1)
            elif keycode == Screen.KEY_RIGHT:
                self.current_page = min(len(TUTORIAL_PAGES) - 1, self.current_page + 1)
            elif keycode == Screen.KEY_ESCAPE:
                break
            elif keycode == 13:  # Enter
                if self.current_page < len(TUTORIAL_PAGES) - 1:
                    self.current_page += 1
                else:
                    break
        self.close()


def show_tutorial():
    view = TUITutorialView()
    view.run()
