from typing import List, Optional
from asciimatics.screen import Screen
from .utils import dPos, show_text, get_keycode
from .constants import Color


class TutorialPage:
    def __init__(self, title: str, content: List[str]):
        self.title = title
        self.content = content


TUTORIAL_PAGES = [
    # Page 1: Welcome
    TutorialPage(
        "Welcome to Cardio!",
        [
            "Cardio is a roguelike deck-building card game inspired by Inscryption.",
            "",
            "Your goal is to defeat the computer opponent in card battles",
            "by dealing damage and reducing their health bar to zero.",
            "",
            "Each run you'll travel through a map, visiting locations,",
            "upgrading your cards, and fighting enemies.",
            "",
            "If you lose all your lives, the run ends - but your card",
            "collection persists for future runs!",
            "",
            "The game auto-saves after each location you visit.",
            "",
            "",
            "Press ← → to navigate, ENTER to advance, ESC to exit tutorial.",
        ],
    ),
    # Page 2: Card Anatomy
    TutorialPage(
        "Card Anatomy",
        [
            "Each card has the following attributes:",
            "",
            "  ┌──────────────────┐",
            "  │ Card Name        │  ← Unique name of the card",
            "  │ 💪💪💪           │  ← POWER: Attack damage dealt",
            "  │ 💓💓💓💓💓       │  ← HEALTH: Hit points (dies at 0)",
            "  │ 🦔🔰             │  ← SKILLS: Special abilities",
            "  │ 1 1    🔥🔥      │  ← Resources & Cost",
            "  └──────────────────┘",
            "",
            "Bottom left shows: Fire produced (🔥) | Spirits produced (👻)",
            "Bottom right shows: Cost to play the card",
            "",
            "Power can be 0 - such cards don't attack but can block.",
            "Health determines how much damage a card can take.",
            "Max values: Power 10, Health 10, Skills 6.",
        ],
    ),
    # Page 3: Resources - Fire
    TutorialPage(
        "Resources: Fire 🔥",
        [
            "Fire is the primary resource for playing powerful cards.",
            "",
            "HOW TO GET FIRE:",
            "  • Sacrifice cards already on YOUR battlefield (line 2)",
            "  • Each sacrificed card gives fire equal to its 'has_fire' value",
            "  • Most cards give 1🔥 when sacrificed",
            "  • Some special cards give 0🔥 or 2+🔥",
            "",
            "HOW TO USE FIRE:",
            "  • Cards show their fire cost in the bottom right (e.g., 🔥🔥 = 2 fire)",
            "  • To play a 2-fire card, sacrifice cards totaling 2+ fire",
            "  • Sacrificed cards are removed from the battlefield",
            "",
            "STRATEGY:",
            "  • Hamster cards (from hamster deck) are perfect sacrifice fodder",
            "  • Plan your sacrifices - don't sacrifice your best blockers!",
            "  • Cards with 0 fire cost can be played for FREE",
        ],
    ),
    # Page 4: Resources - Spirits
    TutorialPage(
        "Resources: Spirits 👻",
        [
            "Spirits are an alternative resource gained when cards die.",
            "",
            "HOW TO GET SPIRITS:",
            "  • Your cards produce spirits when they DIE (not sacrifice!)",
            "  • Each dying card gives spirits equal to its 'has_spirits' value",
            "  • Most cards give 1👻 when they die",
            "  • You start each fight with 3👻",
            "",
            "HOW TO USE SPIRITS:",
            "  • Some cards cost spirits instead of fire",
            "  • Spirit cost shown in bottom right (e.g., 👻👻 = 2 spirits)",
            "  • Spirits are spent from your pool, no sacrifice needed",
            "",
            "KEY DIFFERENCE FROM FIRE:",
            "  • Fire = sacrifice YOUR cards voluntarily",
            "  • Spirits = gained when YOUR cards die in combat",
            "  • A card costs EITHER fire OR spirits, never both",
        ],
    ),
    # Page 5: The Fight Grid
    TutorialPage(
        "The Fight Grid",
        [
            "The battlefield is a grid with 3 horizontal lines and 4 slots:",
            "",
            "  ╔════════╦════════╦════════╦════════╗",
            "  ║ Line 0 │ PREP   │ LINE   │ (Comp) ║  ← Computer's prep line",
            "  ╠════════╬════════╬════════╬════════╣",
            "  ║ Line 1 │ ATTACK │ LINE   │ (Comp) ║  ← Computer's attack line",
            "  ╠════════╬════════╬════════╬════════╣",
            "  ║ Line 2 │ YOUR   │ LINE   │ (You)  ║  ← Your cards go here",
            "  ╚════════╩════════╩════════╩════════╝",
            "    Slot 0   Slot 1   Slot 2   Slot 3",
            "",
            "POSITIONING MATTERS:",
            "  • Cards attack the card DIRECTLY in front of them",
            "  • If no card is in front → attack hits the OPPONENT directly!",
            "  • Place cards strategically to block enemy attacks",
        ],
    ),
    # Page 6: Combat Flow
    TutorialPage(
        "Combat Flow - Each Round",
        [
            "Every round follows this sequence:",
            "",
            "1. COMPUTER PLAYS",
            "   • Computer places new cards in its PREP line (line 0)",
            "   • Cards in prep line do NOT attack yet",
            "",
            "2. YOU DRAW",
            "   • Choose to draw from your DECK or HAMSTER deck",
            "   • Deck = your actual cards, Hamster = sacrifice fodder",
            "",
            "3. YOU PLAY (optional)",
            "   • Play cards from your hand to line 2",
            "   • Pay costs by sacrificing or spending spirits",
            "   • Press 'C' when done to proceed to combat",
            "",
            "4. COMBAT PHASE",
            "   • Your cards attack first (line 2)",
            "   • Computer's attack line strikes (line 1)",
            "   • Computer's prep line tries to move down (0 → 1)",
        ],
    ),
    # Page 7: Combat Details
    TutorialPage(
        "Combat Details",
        [
            "ATTACK RESOLUTION:",
            "  • Cards with 0 power do NOT attack (but can still block)",
            "  • Damage dealt = attacker's power (modified by skills)",
            "  • Excess damage (overkill) passes through to the opponent!",
            "",
            "DAMAGE & WINNING:",
            "  • Each player has a damage bar (5 segments)",
            "  • Taking damage fills the bar",
            "  • First to fill 5 segments LOSES the fight",
            "  • Overflow damage beyond 5 = GEMS for the winner!",
            "",
            "COMPUTER PREP LINE:",
            "  • Cards in prep line (0) try to move to attack line (1)",
            "  • If attack line slot is occupied → card stays in prep",
            "  • Blocking prep movement is a valid strategy!",
            "",
            "DEADLOCK: If damage doesn't change for 10 rounds, computer wins.",
        ],
    ),
    # Page 8: Playing Cards Step-by-Step
    TutorialPage(
        "Playing Cards - Step by Step",
        [
            "To play a card from your hand:",
            "",
            "1. SELECT CARD",
            "   • Use ← → to highlight a card in your hand",
            "   • Press ↑ or ENTER to start playing it",
            "",
            "2. PAY THE COST (if fire cost > 0)",
            "   • Cursor moves to the grid (line 2)",
            "   • Press ↓/ENTER on cards to MARK them for sacrifice",
            "   • Marked cards glow blue",
            "   • Mark enough cards to cover the fire cost",
            "",
            "3. CHOOSE PLACEMENT",
            "   • Once cost is paid, cursor turns GREEN",
            "   • Navigate to an empty slot OR a marked slot",
            "   • Press ↓/ENTER to place your card there",
            "",
            "4. CANCEL ANYTIME",
            "   • Press ESC to cancel and return to hand",
        ],
    ),
    # Page 9: Skills Part 1
    TutorialPage(
        "Card Skills (Part 1)",
        [
            "Skills are special abilities shown as emoji on cards.",
            "",
            "💀 INSTANT DEATH",
            "   Any card damaged by this card dies instantly.",
            "   Does NOT work against opponents directly.",
            "",
            "🐭 FERTILITY",
            "   When played, creates a COPY of itself in your hand.",
            "   Extremely powerful - your cards multiply!",
            "",
            "🪁 SOARING",
            "   Ignores blocking cards, attacks opponent DIRECTLY.",
            "   Can only be blocked by Air Defense.",
            "",
            "🦔 SPINES",
            "   After being attacked, deals 1 damage BACK to attacker.",
            "   Great for punishing aggressive enemies.",
        ],
    ),
    # Page 10: Skills Part 2
    TutorialPage(
        "Card Skills (Part 2)",
        [
            "🚀 AIR DEFENSE",
            "   Can block Soaring cards (otherwise they fly over).",
            "   Essential counter to Soaring enemies.",
            "",
            "🔰 SHIELD",
            "   Absorbs the FIRST 1 damage taken each turn.",
            "   Resets every turn - very tanky!",
            "",
            "🐩 UNDERDOG",
            "   Gains +1 power when facing a STRONGER opponent.",
            "   Even 0-power cards will attack with 1 power!",
            "",
            "🧺 PACKRAT",
            "   When played, DRAW an extra card from your deck.",
            "   Great for card advantage.",
        ],
    ),
    # Page 11: Skills Part 3
    TutorialPage(
        "Card Skills (Part 3)",
        [
            "🍀 LUCKY STRIKE",
            "   50% chance: Instantly KILL the opponent card",
            "   50% chance: Instantly KILL YOURSELF",
            "   High risk, high reward! Doubled power vs opponent directly.",
            "",
            "🩹 REGENERATE",
            "   Heals 1 health at the END of each round.",
            "   Only heals up to original max health.",
            "   Great on high-health cards for sustainability.",
            "",
            "🤕 WEAKNESS",
            "   Deals 1 LESS damage when attacking.",
            "   A negative skill - reduces card effectiveness.",
            "   Can reduce a 1-power card to dealing 0 damage!",
        ],
    ),
    # Page 12: Skill Interactions
    TutorialPage(
        "Skill Interactions",
        [
            "Skills can interact in interesting ways:",
            "",
            "LUCKY STRIKE vs INSTANT DEATH:",
            "   Lucky Strike takes precedence if both present.",
            "",
            "SOARING vs AIR DEFENSE:",
            "   Air Defense blocks Soaring - card fights normally.",
            "",
            "SHIELD vs INSTANT DEATH:",
            "   Shield cannot block Instant Death.",
            "",
            "SPINES + HIGH HEALTH:",
            "   Great combo - enemy keeps taking 1 damage each attack.",
            "",
            "SHIELD + REGENERATE:",
            "   Ultimate tank - absorbs damage and heals it back.",
            "",
            "UNDERDOG + 0 POWER:",
            "   Makes the card actually attack with 1 power!",
        ],
    ),
    # Page 13: The Decks
    TutorialPage(
        "The Decks",
        [
            "During a fight, you have access to multiple decks:",
            "",
            "DRAW DECK (left):",
            "   • Contains your actual cards for this run",
            "   • Cards are shuffled at fight start",
            "   • You draw 3 cards initially",
            "",
            "HAMSTER DECK (right):",
            "   • Contains 10 Hamster cards",
            "   • Hamsters: 1 power, 1 health, 0 cost, 1 fire",
            "   • Perfect for sacrificing to play bigger cards",
            "   • Generated fresh for each fight",
            "",
            "HAND:",
            "   • Cards you can currently play",
            "   • No hand size limit",
            "",
            "DISCARD PILE:",
            "   • Dead and sacrificed cards go here",
            "   • Not accessible during the fight",
        ],
    ),
    # Page 14: The Map
    TutorialPage(
        "The Map",
        [
            "Between fights, you navigate a procedurally generated map.",
            "",
            "LOCATION TYPES:",
            "",
            "  FGT  ⚔️  FIGHT - Battle an enemy (main gameplay)",
            "",
            "  P+1  💪  Power Upgrader - +1 power to ONE card",
            "  H+1  💓  Health Upgrader - +1 health to ONE card",
            "",
            "  P++  💪  Multi Power - +1 power to MULTIPLE cards",
            "  H++  💓  Multi Health - +1 health to MULTIPLE cards",
            "",
            "  SKL  🎰  Skill Lottery - Win a random skill for a card",
            "  TRF  🔄  Skill Transfer - Move a skill between cards",
            "",
            "  ___  ⬜  Empty - Nothing happens, safe passage",
        ],
    ),
    # Page 15: Map Navigation
    TutorialPage(
        "Map Navigation",
        [
            "MAP STRUCTURE:",
            "  • Map is divided into RUNGS (horizontal rows)",
            "  • You start at rung 0 and move upward",
            "  • Each rung has 1-3 locations",
            "",
            "PATHS:",
            "  • Lines connect locations you can travel to",
            "  • You can only move to connected locations",
            "  • Not all paths lead to all locations!",
            "",
            "NAVIGATION:",
            "  • ← → to select next destination",
            "  • ↑ or ENTER to travel there",
            "",
            "STRATEGY:",
            "  • Plan your route ahead (visible locations glow)",
            "  • Balance fights with upgrade locations",
            "  • Empty locations are good for avoiding risk",
            "",
            "The map is SEED-BASED: same seed = same map.",
        ],
    ),
    # Page 16: Player Stats
    TutorialPage(
        "Player Stats",
        [
            "Your persistent stats shown during the game:",
            "",
            "💓 LIVES",
            "   • Start with 2 lives each run",
            "   • Lose a fight = lose 1 life",
            "   • 0 lives = run ends (game over for this run)",
            "   • Lives reset at the start of each new run",
            "",
            "💎 GEMS",
            "   • Earned by dealing SURPLUS damage in fights",
            "   • Damage beyond the 5 needed to win = gems",
            "   • Can be spent at certain locations",
            "   • Persist between runs",
            "",
            "👻 SPIRITS (during fights)",
            "   • Start each fight with 3",
            "   • Gained when your cards die",
            "   • Spent to play spirit-cost cards",
        ],
    ),
    # Page 17: Card Collection
    TutorialPage(
        "Card Collection & Deck Building",
        [
            "COLLECTION:",
            "   • All cards you own across all runs",
            "   • Cards persist even after losing a run",
            "   • Upgraded cards keep their upgrades",
            "",
            "DECK:",
            "   • 6 cards randomly selected from collection each run",
            "   • These are the cards in your draw deck during fights",
            "   • At least one card must have power > 0",
            "",
            "BUILDING YOUR COLLECTION:",
            "   • Win fights to keep your current deck",
            "   • Visit upgrade locations to improve cards",
            "   • Skill lottery to add powerful abilities",
            "",
            "AFTER A RUN:",
            "   • Your deck cards return to your collection",
            "   • All upgrades made during the run are kept!",
        ],
    ),
    # Page 18: Controls Reference
    TutorialPage(
        "Controls Reference",
        [
            "NAVIGATION:",
            "  ← → ↑ ↓    Arrow keys to move cursor",
            "  ENTER      Select / Confirm action",
            "  ESC        Cancel / Go back",
            "",
            "DURING FIGHTS:",
            "  ← →        Select card in hand or deck to draw from",
            "  ↑/ENTER    Play selected card / Confirm draw",
            "  ↓/ENTER    Mark for sacrifice / Confirm placement",
            "  ESC        Cancel card placement",
            "  C          End your turn, start combat phase",
            "",
            "ANYTIME:",
            "  T          Open this Tutorial",
            "  $          Hard quit (exit game immediately)",
            "",
            "DEBUG (if enabled):",
            "  !          Enter debug mode",
        ],
    ),
    # Page 19: Basic Strategy
    TutorialPage(
        "Basic Strategy",
        [
            "EARLY GAME:",
            "  • Use Hamsters as sacrifice fodder liberally",
            "  • Place cards to block enemy attacks",
            "  • Don't let slots stay empty - direct damage hurts!",
            "",
            "RESOURCE MANAGEMENT:",
            "  • Balance drawing from deck vs hamster deck",
            "  • Save spirits for emergency plays",
            "  • Don't sacrifice cards you need for blocking",
            "",
            "COMBAT POSITIONING:",
            "  • Check enemy prep line to anticipate next attacks",
            "  • High-power enemies = block them ASAP",
            "  • Soaring enemies = need Air Defense or take hits",
            "",
            "DAMAGE RACING:",
            "  • Sometimes offense is the best defense",
            "  • Overkill damage goes through - maximize it",
            "  • You attack first each round - use that advantage!",
        ],
    ),
    # Page 20: Advanced Tips
    TutorialPage(
        "Advanced Tips",
        [
            "POWERFUL COMBOS:",
            "  • Fertility cards multiply - prioritize them!",
            "  • Shield + Regenerate = nearly unkillable",
            "  • Instant Death on a 1-power card = efficient removal",
            "  • Packrat maintains card advantage",
            "",
            "SACRIFICE EFFICIENCY:",
            "  • 2-fire cards can replace a 1-fire sacrifice target",
            "  • Place in marked slots to 'replace' sacrificed cards",
            "  • Cards with 0 has_fire can't be sacrificed",
            "",
            "BLOCKING PREP LINE:",
            "  • Keep slots occupied to prevent prep → attack moves",
            "  • Stalling can buy time to set up",
            "",
            "UPGRADE PRIORITY:",
            "  • Power upgrades = more damage",
            "  • Health upgrades = better survival",
            "  • Skills on 0-cost cards = free value",
        ],
    ),
    # Page 21: Deadlock & Edge Cases
    TutorialPage(
        "Deadlock & Edge Cases",
        [
            "DEADLOCK MECHANIC:",
            "  • If damage doesn't change for 5 rounds, warning appears",
            "  • After 5 more rounds of no change, COMPUTER WINS",
            "  • Prevents infinite stalemates",
            "  • You'll see '🚨 Deadlock imminent' with countdown",
            "",
            "EDGE CASES:",
            "  • 0-power cards never attack (even with Underdog...)",
            "    Wait, Underdog DOES make 0-power cards attack with 1!",
            "  • Empty decks = can only draw from hamster deck",
            "  • Cards can overkill themselves from Spines",
            "",
            "WINNING/LOSING:",
            "  • Win = opponent reaches 5 damage first",
            "  • Lose = you reach 5 damage first",
            "  • Both reaching simultaneously = still lose (you're slower)",
            "",
            "Cards process damage immediately, not at end of turn.",
        ],
    ),
    # Page 22: Good Luck
    TutorialPage(
        "Ready to Play!",
        [
            "You now know everything you need to play Cardio!",
            "",
            "QUICK REMINDERS:",
            "  • Draw a card each turn (deck or hamster)",
            "  • Play cards by paying fire (sacrifice) or spirits",
            "  • Press 'C' to end your turn and fight",
            "  • Block enemy attacks by placing cards opposite them",
            "  • First to 5 damage loses!",
            "",
            "ACCESS THIS TUTORIAL:",
            "  • Press 'T' anytime during the game",
            "  • Run with --tutorial flag",
            "",
            "",
            "",
            "Good luck and have fun! 🎮",
            "",
            "Press ESC or ENTER to exit and start playing!",
        ],
    ),
]


class TutorialOverlay:
    """Renders tutorial on an existing screen without reopening it."""

    def __init__(self, screen: Screen):
        self.screen = screen
        self.current_page = 0

    def draw_page(self):
        self.screen.clear_buffer(0, 0, 0)
        page = TUTORIAL_PAGES[self.current_page]

        # Title bar
        title_text = f"══════ {page.title} ══════"
        title_x = max(0, self.screen.width // 2 - len(title_text) // 2)
        show_text(self.screen, dPos(title_x, 2), title_text, color=Color.YELLOW)

        # Content area
        content_start_y = 5
        content_start_x = 8
        for i, line in enumerate(page.content):
            show_text(
                self.screen,
                dPos(content_start_x, content_start_y + i),
                line,
                color=Color.WHITE,
            )

        # Page indicator
        page_text = f"[ Page {self.current_page + 1} / {len(TUTORIAL_PAGES)} ]"
        page_x = self.screen.width // 2 - len(page_text) // 2
        show_text(self.screen, dPos(page_x, self.screen.height - 5), page_text, color=Color.GRAY)

        # Navigation help
        nav_text = "← Previous  |  → Next  |  ENTER Advance  |  ESC Exit"
        nav_x = self.screen.width // 2 - len(nav_text) // 2
        show_text(self.screen, dPos(nav_x, self.screen.height - 3), nav_text, color=Color.CYAN)

        self.screen.refresh()

    def run(self):
        """Run the tutorial overlay. Returns when user exits."""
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


def show_tutorial_overlay(screen: Screen) -> None:
    """Show the tutorial on an existing screen."""
    overlay = TutorialOverlay(screen)
    overlay.run()


def show_tutorial_standalone() -> None:
    """Show tutorial with its own screen (for --tutorial flag)."""
    screen = Screen.open(unicode_aware=True)
    try:
        overlay = TutorialOverlay(screen)
        overlay.run()
    finally:
        screen.close()
