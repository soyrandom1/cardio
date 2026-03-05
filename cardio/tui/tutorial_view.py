"""Tutorial system for Cardio.

Provides a comprehensive tutorial accessible from anywhere in the game via 'T' key.
"""

from typing import List, Optional, Callable
from asciimatics.screen import Screen
from .utils import dPos, show_text, get_keycode
from .constants import Color


class TutorialPage:
    def __init__(self, title: str, content: List[str]):
        self.title = title
        self.content = content


TUTORIAL_PAGES = [
    # === INTRODUCTION ===
    TutorialPage(
        "Welcome to Cardio!",
        [
            "Cardio is a roguelike deck-building card game inspired by Inscryption.",
            "",
            "Your goal: Defeat the computer opponent in card battles by dealing",
            "damage. Reduce their health bar to zero before they do the same to you!",
            "",
            "ROGUELIKE ELEMENTS:",
            "  • Each 'run' is a journey through a procedurally generated map",
            "  • If you lose all lives, your run ends",
            "  • Your card collection persists between runs",
            "  • Upgrade and improve cards to build a powerful collection",
            "",
            "THE CORE LOOP:",
            "  1. Navigate the map and choose locations to visit",
            "  2. Fight enemies, upgrade cards, or gain new abilities",
            "  3. Win fights to progress; lose and you lose a life",
            "  4. Reach as far as you can before running out of lives!",
        ],
    ),
    TutorialPage(
        "Game Structure",
        [
            "RUNS:",
            "  • A run is one attempt to progress through the map",
            "  • Each run uses a random seed that determines the entire map",
            "  • Runs are infinite - go as far as your skill allows!",
            "",
            "RUNGS:",
            "  • The map is divided into 'rungs' (vertical levels)",
            "  • You start at rung 0 and progress upward",
            "  • Each rung has 1-3 locations to choose from",
            "",
            "PATHS:",
            "  • Not all locations connect to all locations on the next rung",
            "  • Plan your route - some paths lead to better opportunities",
            "  • You can see several rungs ahead to plan your strategy",
            "",
            "GAME STATE:",
            "  • Progress is auto-saved after each location",
            "  • Close the game anytime; it will resume where you left off",
        ],
    ),

    # === CARDS ===
    TutorialPage(
        "Card Anatomy - Overview",
        [
            "Each card has these core attributes:",
            "",
            "  ┌──────────────────┐",
            "  │ Card Name        │  ← Unique identifier",
            "  │ 💪💪💪           │  ← POWER: Damage dealt when attacking",
            "  │ 💓💓💓💓💓       │  ← HEALTH: Damage it can take before dying",
            "  │ 🦔🔰             │  ← SKILLS: Special abilities (0-6)",
            "  │ 1 1    🔥🔥      │",
            "  └──────────────────┘",
            "     ↑        ↑",
            "   Has      Costs",
            "",
            "POWER (💪): How much damage this card deals per attack.",
            "            Cards with 0 power don't attack at all.",
            "",
            "HEALTH (💓): How much damage the card can absorb.",
            "             When health reaches 0, the card dies.",
        ],
    ),
    TutorialPage(
        "Card Anatomy - Resources",
        [
            "Cards have two resource systems: FIRE and SPIRITS",
            "",
            "FIRE (🔥):",
            "  • 'Costs Fire' = How much fire needed to PLAY the card",
            "  • 'Has Fire' = How much fire produced when SACRIFICED",
            "  • You sacrifice cards already on the field to generate fire",
            "  • Most cards have 1 fire and cost 0-3 fire",
            "",
            "SPIRITS (👻):",
            "  • 'Costs Spirits' = Spirits needed to PLAY the card",
            "  • 'Has Spirits' = Spirits produced when card DIES in combat",
            "  • You start each fight with 3 spirits",
            "  • Spirits accumulate as your cards die",
            "",
            "IMPORTANT: Cards cost EITHER fire OR spirits, never both!",
            "           Cards with 0 cost can be played for free.",
        ],
    ),
    TutorialPage(
        "Card Costs - Fire System",
        [
            "PAYING FIRE COSTS:",
            "",
            "To play a card that costs fire, you must SACRIFICE cards:",
            "",
            "  1. Select a card from your hand that costs fire",
            "  2. Mark cards on the battlefield to sacrifice",
            "  3. Each sacrificed card gives fire equal to its 'has_fire' value",
            "  4. Once you have enough fire, choose where to place your card",
            "",
            "EXAMPLE:",
            "  • You want to play a card that costs 🔥🔥 (2 fire)",
            "  • You have two Hamsters on the field (each has 1 fire)",
            "  • Mark both Hamsters as sacrifices → they provide 2 fire",
            "  • Your new card can now be placed",
            "",
            "SACRIFICE RULES:",
            "  • Sacrificed cards are removed immediately",
            "  • You can place your new card where a sacrifice was",
            "  • Sacrificing does NOT produce spirits (only death does)",
        ],
    ),
    TutorialPage(
        "Card Costs - Spirit System",
        [
            "PAYING SPIRIT COSTS:",
            "",
            "Spirit-cost cards use your accumulated spirits:",
            "",
            "  • You start each fight with 3 spirits (👻👻👻)",
            "  • When YOUR cards die in combat, you gain spirits",
            "  • Each dead card gives spirits equal to its 'has_spirits' value",
            "  • Spirit costs are paid from your spirit pool automatically",
            "",
            "STRATEGY:",
            "  • Spirit cards don't require sacrifices",
            "  • They can be played even with an empty board",
            "  • Save spirits for emergencies or powerful plays",
            "  • Let cheap cards die to fuel expensive spirit cards",
            "",
            "HAMSTER CARDS:",
            "  • The hamster deck provides free 0-cost cards",
            "  • Use hamsters as sacrifice fodder for fire-cost cards",
            "  • Hamsters have low stats but are unlimited during fights",
        ],
    ),
    TutorialPage(
        "Card Potency",
        [
            "POTENCY: A measure of how 'good' a card is.",
            "",
            "Potency is calculated from:",
            "  • Power (×2 weight)",
            "  • Health (×2 weight)",
            "  • Skills (each skill has a potency value)",
            "  • Resource values (fire/spirits it has)",
            "  • Costs (higher cost = lower effective potency)",
            "  • Zero-cost bonus (+10 for free cards)",
            "",
            "POTENCY USES:",
            "  • Starting deck selection favors balanced potency",
            "  • Shop prices (when implemented) scale with potency",
            "  • Lottery odds favor lower-potency cards",
            "",
            "HUMAN VS COMPUTER POTENCY:",
            "  • Human potency includes resource management",
            "  • Computer potency ignores costs (AI doesn't pay)",
            "  • This balances the game - AI has 'free' cards",
        ],
    ),

    # === THE GRID ===
    TutorialPage(
        "The Fight Grid",
        [
            "Battles take place on a 3-row grid:",
            "",
            "  ═══════════════════════════════════════════",
            "  LINE 0:  [Prep]  [Prep]  [Prep]  [Prep]    ← Computer's PREP line",
            "  ───────────────────────────────────────────",
            "  LINE 1:  [Card]  [Card]  [Card]  [Card]    ← Computer's ATTACK line",
            "  ═══════════════════════════════════════════",
            "           ↑↓      ↑↓      ↑↓      ↑↓        ← Cards attack vertically",
            "  ═══════════════════════════════════════════",
            "  LINE 2:  [Card]  [Card]  [Card]  [Card]    ← YOUR line",
            "  ═══════════════════════════════════════════",
            "",
            "SLOTS: The grid has 4 columns (slots 0-3).",
            "       Each slot is a vertical 'lane' where cards face off.",
            "",
            "POSITIONING: Place cards strategically to block enemy attacks",
            "             or to hit empty slots for direct damage!",
        ],
    ),
    TutorialPage(
        "Grid Lines Explained",
        [
            "LINE 0 - COMPUTER'S PREP LINE:",
            "  • New computer cards appear here first",
            "  • Cards in prep line do NOT attack yet",
            "  • At end of round, they try to move to Line 1",
            "  • If Line 1 is occupied, they wait in prep",
            "",
            "LINE 1 - COMPUTER'S ATTACK LINE:",
            "  • Computer cards attack from here",
            "  • They attack the card directly below (Line 2)",
            "  • If no card below, they attack YOU directly!",
            "",
            "LINE 2 - YOUR LINE:",
            "  • Your cards go here",
            "  • They attack the card directly above (Line 1)",
            "  • If no card above, they attack the COMPUTER directly!",
            "",
            "KEY INSIGHT: Empty slots = direct damage opportunities!",
        ],
    ),
    TutorialPage(
        "Attack Mechanics",
        [
            "HOW ATTACKS WORK:",
            "",
            "  1. Attacker's POWER determines damage dealt",
            "  2. Defender's HEALTH is reduced by that damage",
            "  3. If health drops to 0, the card DIES",
            "  4. Excess damage 'spills over' to the agent behind",
            "",
            "DAMAGE SPILLOVER:",
            "  • If you deal 5 damage to a card with 3 health...",
            "  • The card dies AND 2 damage hits the opponent!",
            "  • This is how you win - accumulate damage on the enemy",
            "",
            "DIRECT ATTACKS:",
            "  • When no opposing card exists, damage goes directly to agent",
            "  • Use Soaring skill to bypass blockers entirely",
            "",
            "ZERO POWER:",
            "  • Cards with 0 power don't attack at all",
            "  • They can still block and use defensive skills",
        ],
    ),

    # === COMBAT ===
    TutorialPage(
        "Combat - Round Structure",
        [
            "Each round of combat follows this sequence:",
            "",
            "PHASE 1 - COMPUTER PLAYS:",
            "  • Computer places new cards in prep line (Line 0)",
            "  • Strategy determines which cards and where",
            "",
            "PHASE 2 - YOU DRAW:",
            "  • Choose to draw from DRAW deck or HAMSTER deck",
            "  • Draw deck has your actual cards",
            "  • Hamster deck has unlimited free hamsters",
            "",
            "PHASE 3 - YOU PLAY:",
            "  • Play any number of cards from your hand",
            "  • Pay costs via sacrifice or spirits",
            "  • Press 'C' when ready to end your turn",
            "",
            "PHASE 4 - COMBAT:",
            "  • Line 2 (your cards) attacks first",
            "  • Line 1 (computer's cards) attacks second",
            "  • Line 0 tries to move down to Line 1",
        ],
    ),
    TutorialPage(
        "Combat - Damage & Victory",
        [
            "THE DAMAGE SCALE:",
            "",
            "  Computer ████████████████████  You",
            "           ←── 5 ──┼── 5 ──→",
            "",
            "  • Damage to computer fills from the left",
            "  • Damage to you fills from the right",
            "  • First to accumulate 5 damage LOSES",
            "",
            "WINNING:",
            "  • Deal 5+ damage to the computer",
            "  • Any excess damage beyond 5 becomes GEMS (💎)",
            "  • Gems can be spent at certain locations",
            "",
            "LOSING:",
            "  • Take 5+ damage from the computer",
            "  • You lose 1 LIFE (💓)",
            "  • If lives reach 0, your RUN ENDS",
            "  • But your card collection survives for next run!",
        ],
    ),
    TutorialPage(
        "Combat - Deadlock",
        [
            "WHAT IS DEADLOCK?",
            "",
            "A deadlock occurs when neither side can deal damage:",
            "  • Both have blocking cards",
            "  • No progress is being made",
            "  • The game detects this to prevent infinite loops",
            "",
            "DEADLOCK DETECTION:",
            "  • After 5 rounds with no damage change → warning appears",
            "  • '🚨 Deadlock imminent 🚨' with countdown",
            "  • You have 5 more rounds to break the deadlock",
            "",
            "IF DEADLOCK COMPLETES:",
            "  • Computer wins automatically!",
            "  • You lose a life",
            "",
            "BREAKING DEADLOCK:",
            "  • Play cards that bypass blockers (Soaring)",
            "  • Use Instant Death to clear strong defenders",
            "  • Sacrifice to reposition your cards",
        ],
    ),
    TutorialPage(
        "Combat - Decks",
        [
            "During fights, you have 4 decks:",
            "",
            "DRAW DECK:",
            "  • Contains your actual cards (from main deck)",
            "  • Shuffled at fight start",
            "  • Draw from here for your real cards",
            "",
            "HAMSTER DECK:",
            "  • Contains 10 Hamster cards",
            "  • Hamsters: 1 power, 1 health, 0 cost, 1 fire",
            "  • Use as sacrifice fodder or emergency blockers",
            "",
            "HAND:",
            "  • Cards you've drawn and can play",
            "  • Starts with 3 cards from draw deck",
            "",
            "USED (DISCARD):",
            "  • Cards that died or were sacrificed go here",
            "  • Not reshuffled (fight ends before needed)",
        ],
    ),

    # === SKILLS ===
    TutorialPage(
        "Skills Overview",
        [
            "Cards can have 0-6 SKILLS (special abilities).",
            "",
            "SKILL PROPERTIES:",
            "  • Each skill has a symbol shown on the card",
            "  • Skills have potency values (+/- card strength)",
            "  • Some skills only work for human OR computer",
            "  • Skills cannot stack (max 1 of each type per card)",
            "",
            "SKILL TIMING:",
            "  • Some activate before attacking (pre_attack)",
            "  • Some activate after attacking (post_attack)",
            "  • Some activate at round end (post_round)",
            "  • Some are passive/always active",
            "",
            "SKILL INTERACTIONS:",
            "  • Lucky Strike overrides Instant Death",
            "  • Air Defense blocks Soaring",
            "  • Shield absorbs damage before health",
        ],
    ),
    TutorialPage(
        "Skills - Offensive",
        [
            "💀 INSTANT DEATH (Potency: +7)",
            "  • Kills ANY card it damages, regardless of health",
            "  • No effect on direct agent attacks",
            "  • Powerful against high-health defenders",
            "",
            "🪁 SOARING (Potency: +2)",
            "  • Ignores blockers, attacks agent directly",
            "  • Blocked by Air Defense skill",
            "  • Great for dealing consistent damage",
            "",
            "🍀 LUCKY STRIKE (Potency: 0)",
            "  • 50% chance: Instant kill opponent",
            "  • 50% chance: Your card dies instead!",
            "  • Against agents: doubles power if lucky",
            "  • High risk, high reward",
            "",
            "🐩 UNDERDOG (Potency: +5)",
            "  • +1 power when facing stronger opponent",
            "  • Even 0-power cards gain 1 power and attack",
        ],
    ),
    TutorialPage(
        "Skills - Defensive",
        [
            "🔰 SHIELD (Potency: +7)",
            "  • Absorbs 1 damage per TURN (not per attack)",
            "  • Resets each turn",
            "  • Excellent on high-health cards",
            "",
            "🦔 SPINES (Potency: +3)",
            "  • Attacker takes 1 damage after hitting this card",
            "  • Damages the attacker, not kills",
            "  • Good for whittling down attackers",
            "",
            "🚀 AIR DEFENSE (Potency: +1)",
            "  • Blocks Soaring cards (they can't bypass)",
            "  • Situational but crucial counter",
            "",
            "🩹 REGENERATE (Potency: +5)",
            "  • Heals 1 health at end of each round",
            "  • Cannot exceed original health",
            "  • Makes cards very hard to kill over time",
        ],
    ),
    TutorialPage(
        "Skills - Utility",
        [
            "🐭 FERTILITY (Potency: +9, Human only)",
            "  • Creates a COPY of the card in your hand when played",
            "  • The copy also has Fertility!",
            "  • Extremely powerful - fills your hand",
            "",
            "🧺 PACKRAT (Potency: +6, Human only)",
            "  • Draw an extra card when played",
            "  • Card comes from draw deck (not hamster)",
            "  • Good for hand advantage",
            "",
            "🤕 WEAKNESS (Potency: -2)",
            "  • Deals 1 LESS damage when attacking",
            "  • NEGATIVE skill - reduces card's power",
            "  • Can reduce damage to 0 (card doesn't attack)",
            "",
            "NOTE: Fertility and Packrat only work for the human player.",
            "      Computer cards with these skills don't benefit.",
        ],
    ),

    # === MAP & LOCATIONS ===
    TutorialPage(
        "Map Navigation",
        [
            "THE MAP:",
            "  • Shows your current position and available paths",
            "  • Current location marked with [ brackets ]",
            "  • Accessible locations highlighted",
            "  • Lines show which paths connect locations",
            "",
            "READING THE MAP:",
            "  • You can see 5 rungs ahead",
            "  • Plan your route based on location types",
            "  • Not all paths lead everywhere - choose wisely!",
            "",
            "MOVING:",
            "  • Use LEFT/RIGHT to select next location",
            "  • Press UP or ENTER to move there",
            "  • Once you move, you cannot go back",
            "",
            "MAP INFO SHOWN:",
            "  • Current rung number",
            "  • Game seed (for sharing/replaying)",
            "  • Your stats (lives, gems, spirits)",
        ],
    ),
    TutorialPage(
        "Location Types - Combat",
        [
            "⚔️ FGT - FIGHT LOCATION",
            "  • Battle against the computer",
            "  • Most common location type",
            "  • Win to progress and earn gems",
            "  • Lose to lose a life",
            "",
            "⬜ ___ - EMPTY LOCATION", 
            "  • Nothing happens here",
            "  • Safe passage",
            "  • Good for avoiding fights when low on health",
            "",
            "FIGHT DIFFICULTY:",
            "  • Computer strategy varies",
            "  • Later rungs may have harder opponents",
            "  • Same seed = same fights (for practice)",
        ],
    ),
    TutorialPage(
        "Location Types - Upgrades",
        [
            "💪 P+1 / UPU - POWER UPGRADER",
            "  • Pick a card to gain +1 power permanently",
            "  • Safe, guaranteed upgrade",
            "",
            "💓 H+1 / UHU - HEALTH UPGRADER", 
            "  • Pick a card to gain +1 health permanently",
            "  • Safe, guaranteed upgrade",
            "",
            "💪🔄 P++ / UP* - MULTI POWER UPGRADER",
            "  • Can upgrade power MULTIPLE times",
            "  • BUT: Each upgrade has increasing risk",
            "  • Card might be DESTROYED!",
            "  • High risk, high reward",
            "",
            "💓🔄 H++ / UH* - MULTI HEALTH UPGRADER",
            "  • Same as above but for health",
            "  • Risk increases with each upgrade",
            "  • Know when to stop!",
        ],
    ),
    TutorialPage(
        "Location Types - Skills",
        [
            "🎰 SKL - SKILL LOTTERY",
            "  • Win a random skill for one of your cards",
            "  • Probability weighted by skill potency",
            "  • Lower potency skills are more common",
            "  • Choose which card receives the skill",
            "",
            "🔄 TRF - SKILL TRANSFERER",
            "  • Move a skill from one card to another",
            "  • Source card LOSES the skill",
            "  • Target card GAINS the skill",
            "  • Cannot transfer to card that has max skills (6)",
            "",
            "SKILL STRATEGY:",
            "  • Stack skills on your best cards",
            "  • Transfer away from cards you might lose",
            "  • Some skill combinations are very powerful:",
            "    - Shield + Regenerate = Very tanky",
            "    - Soaring + High Power = Consistent damage",
            "    - Fertility + Any = Card advantage",
        ],
    ),

    # === STRATEGY ===
    TutorialPage(
        "Strategy - Deck Building",
        [
            "DECK COMPOSITION:",
            "  • You play with 6 cards from your collection",
            "  • Balance free cards and expensive powerful cards",
            "  • Include at least some cards with power > 0",
            "",
            "COLLECTION MANAGEMENT:",
            "  • Your collection persists between runs",
            "  • Upgrade your best cards at upgrade locations",
            "  • New cards can be gained at certain locations",
            "",
            "COST CURVE:",
            "  • Too many expensive cards = slow start",
            "  • Too many cheap cards = weak late game",
            "  • Aim for mix: some 0-cost, some 1-2 cost",
            "",
            "SYNERGIES:",
            "  • Fertility cards multiply - very strong",
            "  • Packrat helps draw your good cards",
            "  • Shield + high health = excellent blocker",
        ],
    ),
    TutorialPage(
        "Strategy - Combat Tips",
        [
            "OPENING:",
            "  • Play free cards early to establish board",
            "  • Hamsters are great sacrifice fodder",
            "  • Don't empty your hand - save options",
            "",
            "POSITIONING:",
            "  • Block lanes with high-health cards",
            "  • Leave lanes open if enemy is weak there",
            "  • Sometimes letting cards die builds spirits",
            "",
            "RESOURCE MANAGEMENT:",
            "  • Start with 3 spirits - spend wisely",
            "  • Sacrifice strategically for big plays",
            "  • Dead cards give spirits - plan deaths",
            "",
            "KNOWING WHEN TO TAKE DAMAGE:",
            "  • You can take up to 4 damage safely",
            "  • Sometimes eating damage > losing good cards",
            "  • Watch the deadlock counter!",
        ],
    ),
    TutorialPage(
        "Strategy - Advanced",
        [
            "READING THE OPPONENT:",
            "  • Watch what cards appear in prep line",
            "  • Plan your blocks accordingly",
            "  • High power threats need answers",
            "",
            "SACRIFICE TIMING:",
            "  • Don't sacrifice too early",
            "  • Damaged cards are good sacrifices",
            "  • Consider Spines/Shield before sacrificing",
            "",
            "SKILL PRIORITY:",
            "  • Instant Death beats any blocker",
            "  • Soaring bypasses (unless Air Defense)",
            "  • Lucky Strike is last resort",
            "",
            "DEADLOCK MANAGEMENT:",
            "  • When stalled, think how to break through",
            "  • Sacrifice for bigger cards",
            "  • Soaring bypasses most defenses",
            "  • Sometimes calculated losses win fights",
        ],
    ),

    # === CONTROLS ===
    TutorialPage(
        "Controls - Navigation",
        [
            "UNIVERSAL CONTROLS:",
            "  ← → ↑ ↓    Arrow keys move cursor",
            "  Enter      Select / Confirm action",
            "  Esc        Cancel / Go back",
            "  T          Open this tutorial (anytime!)",
            "  $          Hard quit (exit immediately)",
            "",
            "MAP SCREEN:",
            "  ← →        Choose next location",
            "  ↑ / Enter  Move to selected location",
            "  T          Open tutorial",
            "",
            "CARD SELECTION (Upgrades, etc.):",
            "  ← → ↑ ↓    Navigate between cards",
            "  Enter      Select card",
            "  Esc        Cancel (when applicable)",
        ],
    ),
    TutorialPage(
        "Controls - Combat",
        [
            "DRAWING CARDS:",
            "  ← →        Switch between Draw/Hamster deck",
            "  ↑ / Enter  Draw from selected deck",
            "",
            "PLAYING CARDS:",
            "  ← →        Select card in hand",
            "  ↑ / Enter  Start playing selected card",
            "",
            "PLACING CARDS:",
            "  ← →        Choose grid slot",
            "  ↓ / Enter  Mark sacrifice OR confirm placement",
            "  Esc        Cancel and return to hand",
            "",
            "ENDING TURN:",
            "  C          End your turn, start combat phase",
            "",
            "TIPS:",
            "  • You can play multiple cards per turn",
            "  • Press C only when ready for combat",
            "  • Watch animations to understand what happened",
        ],
    ),
    TutorialPage(
        "Tips & Tricks",
        [
            "GENERAL TIPS:",
            "  • Tutorial is always available (press T)",
            "  • Game auto-saves after each location",
            "  • Same seed = same map (share with friends!)",
            "",
            "COMBAT TIPS:",
            "  • Empty enemy lanes = free damage",
            "  • Hamsters are unlimited - use them!",
            "  • Watch for Soaring - it bypasses your blockers",
            "  • Shield resets each turn - time your attacks",
            "",
            "COLLECTION TIPS:",
            "  • Upgrade cards that survive often",
            "  • Fertility cards are extremely valuable",
            "  • Transfer skills from weak cards to strong ones",
            "",
            "RISK MANAGEMENT:",
            "  • Multi-upgraders can destroy cards!",
            "  • Know when to stop upgrading",
            "  • Keep backup cards in collection",
        ],
    ),
    TutorialPage(
        "Good Luck!",
        [
            "You've completed the Cardio tutorial!",
            "",
            "REMEMBER:",
            "  • Press T anytime to return here",
            "  • Experiment with different strategies",
            "  • Learn from losses - they're part of roguelikes!",
            "  • Your collection grows over time",
            "",
            "CARDIO IS COMMUNITY-DRIVEN:",
            "  • Report bugs on GitHub",
            "  • Suggest new ideas in Discussions",
            "  • Contributions are welcome!",
            "",
            "═══════════════════════════════════════════════",
            "",
            "              Now go play! 🎮",
            "",
            "           Press ESC or ENTER to exit",
        ],
    ),
]


class TUITutorialView:
    """Tutorial view that can overlay any screen."""

    def __init__(self, screen: Screen):
        self.screen = screen
        self.current_page = 0
        self.buffer_backup = None

    def _backup_screen(self):
        """Save the current screen state."""
        # Store the double buffer content
        width = self.screen.width
        height = self.screen.height
        self.buffer_backup = []
        for y in range(height):
            row = []
            for x in range(width):
                # Get character at position - using internal buffer
                char_data = self.screen.get_from(x, y)
                row.append(char_data)
            self.buffer_backup.append(row)

    def _restore_screen(self):
        """Restore the previous screen state."""
        if self.buffer_backup is None:
            return
        for y, row in enumerate(self.buffer_backup):
            for x, char_data in enumerate(row):
                if char_data is not None:
                    char, fg, attr, bg = char_data
                    self.screen.print_at(
                        chr(char) if isinstance(char, int) else char,
                        x, y,
                        colour=fg,
                        attr=attr,
                        bg=bg
                    )
        self.screen.refresh()

    def draw_page(self):
        """Draw the current tutorial page."""
        self.screen.clear_buffer(0, 0, 0)
        page = TUTORIAL_PAGES[self.current_page]

        # Title bar
        title_bar = "═" * (len(page.title) + 8)
        title_pos = dPos(self.screen.width // 2 - len(title_bar) // 2, 2)
        show_text(self.screen, title_pos, title_bar, color=Color.YELLOW)
        title_text = f"║   {page.title}   ║"
        show_text(self.screen, title_pos + (0, 1), title_text, color=Color.YELLOW)
        show_text(self.screen, title_pos + (0, 2), title_bar, color=Color.YELLOW)

        # Content
        content_start = dPos(8, 7)
        for i, line in enumerate(page.content):
            color = Color.WHITE
            # Highlight headers (lines ending with :)
            if line.endswith(":") and not line.startswith(" "):
                color = Color.CYAN
            # Highlight bullet points
            elif line.strip().startswith("•"):
                color = Color.WHITE
            # Highlight examples
            elif line.strip().startswith("EXAMPLE"):
                color = Color.GREEN
            show_text(self.screen, content_start + (0, i), line, color=color)

        # Progress bar
        progress_width = 40
        progress_filled = int((self.current_page + 1) / len(TUTORIAL_PAGES) * progress_width)
        progress_bar = "█" * progress_filled + "░" * (progress_width - progress_filled)
        progress_pos = dPos(self.screen.width // 2 - progress_width // 2, self.screen.height - 6)
        show_text(self.screen, progress_pos, f"[{progress_bar}]", color=Color.BLUE)

        # Page indicator
        page_text = f"Page {self.current_page + 1} of {len(TUTORIAL_PAGES)}"
        page_pos = dPos(self.screen.width // 2 - len(page_text) // 2, self.screen.height - 4)
        show_text(self.screen, page_pos, page_text, color=Color.GRAY)

        # Navigation help
        nav_parts = []
        if self.current_page > 0:
            nav_parts.append("← Previous")
        if self.current_page < len(TUTORIAL_PAGES) - 1:
            nav_parts.append("→ Next")
        nav_parts.append("ESC Exit")
        nav_text = "  |  ".join(nav_parts)
        nav_pos = dPos(self.screen.width // 2 - len(nav_text) // 2, self.screen.height - 2)
        show_text(self.screen, nav_pos, nav_text, color=Color.CYAN)

        self.screen.refresh()

    def run(self) -> None:
        """Run the tutorial interaction loop."""
        self._backup_screen()

        try:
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
                elif keycode in (ord("t"), ord("T")):
                    # Already in tutorial, ignore
                    pass
        finally:
            self._restore_screen()


def show_tutorial_overlay(screen: Screen) -> None:
    """Show tutorial as an overlay on the current screen."""
    tutorial = TUITutorialView(screen)
    tutorial.run()


def show_tutorial_standalone() -> None:
    """Show tutorial in a new screen (for standalone use)."""
    screen = Screen.open(unicode_aware=True)
    try:
        tutorial = TUITutorialView(screen)
        tutorial.run()
    finally:
        screen.close()
