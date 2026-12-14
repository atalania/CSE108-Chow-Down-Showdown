# game/intensity.py (owner: Briana :3)
# We currently have bot intensity already implemented this is for round-based intensity where later rounds 
# get harder and the definition of how hard below
#
# Rounds     1             2              3                4                5
# 3         base          base           hard
# 4         base          base           hard             hard 
# 5         base          base           hard          hard w/debuff     very hard
#
# hard: food speed at x1.2, spawn gap x0.85, chance of bad items falling x1.5
# hard with debuff: food speed at x1.2, spawn gap x0.85, chance of bad items falling x1.5, one debuff for the round 
# very hard: food speed at x1.35, spawn gap x0.75, chance of bad items falling x2, debuff and frenzy that arielle made 

import random

TIERS = {
    "base":        {"speed": 1.0,  "gap": 1.0,  "bad": 1.0, "debuff": False, "frenzy_at": 0.5},
    "hard":        {"speed": 1.2,  "gap": 0.85, "bad": 1.5, "debuff": False, "frenzy_at": 0.5},
    "hard_debuff": {"speed": 1.2,  "gap": 0.85, "bad": 1.5, "debuff": True,  "frenzy_at": 0.5},
    "very_hard":   {"speed": 1.35, "gap": 0.75, "bad": 2.0, "debuff": True,  "frenzy_at": 0.3},
}

SCHEDULE = {
    1: ["base"],
    2: ["base", "base"],
    3: ["base", "base", "hard"],
    4: ["base", "base", "hard", "hard"],
    5: ["base", "base", "hard", "hard_debuff", "very_hard"],
}

#Get creative with these debuffs i want to add some other ones so I'll come back to this!

DEBUFFS = {
    "full_bellies": {"name": "Full Bellies", "icon": "🍽️",
                     "description": "Everyone's stuffed. All animals move slower."},
    "sticky_paws":  {"name": "Sticky Paws", "icon": "🍯",
                     "description": "No special abilities this round!"},
    "butter_floor": {"name": "Butter Floor", "icon": "🧈",
                     "description": "Slippery floor! You keep sliding after you stop."},
    "topsy_turvy":  {"name": "Topsy Turvy", "icon": "🙃",
                     "description": "Left is right and right is left!"},
    "tiny_mouths":  {"name": "Tiny Mouths", "icon": "🤏",
                     "description": "Everyone's mouths shrank. Snacks are harder to catch."},
    "sleepy_pets":  {"name": "Sleepy Pets", "icon": "😴",
                     "description": "Abilities take twice as long to recharge."},
}
FULL_BELLIES_SPEED = 0.5 
TINY_MOUTHS_REACH = 0.6     
CLUMSY_BAD_MULT = 2         
GLASS_JAW_HEARTS = 2
SLEEPY_COOLDOWN_MULT = 2
BUTTER_GRIP = 3          

def get_tier(round_number, total_rounds):
    """Tier name for this round. Anything out of range falls back to base."""
    schedule = SCHEDULE.get(total_rounds)
    if schedule is None or not 1 <= round_number <= len(schedule):
        return "base"
    return schedule[round_number - 1]


def roll_debuff(tier_name, used=()):
    """Pick a random debuff for the round, or None if this tier doesn't get one.

    Debuffs in `used` are skipped, so a match can hand out a different one
    each debuff round. If every debuff was already used, any of them can return.
    """
    if not TIERS[tier_name]["debuff"]:
        return None
    pool = [name for name in DEBUFFS if name not in used]
    if not pool:
        pool = list(DEBUFFS)
    return random.choice(pool)


# ---------- Debuff showcase (an optional bonus round at the very end) ----------
# The host can tick "Debuff showcase round" in the lobby. That adds one extra
# round after the normal ones, always SHOWCASE_SECONDS long, where every debuff
# takes a turn in this order, one at a time, each with its own banner.
# Food falls like a "hard" round so there's plenty to catch while it plays.
SHOWCASE_SECONDS = 20
SHOWCASE_ORDER = [
    "full_bellies",   # easy to see: everyone slows down
    "topsy_turvy",    # the funny one
    "butter_floor",
    "tiny_mouths",
    "sleepy_pets",    # before Sticky Paws, so powers still work and show the long recharge
    "sticky_paws",
]
TIERS["showcase"] = {"speed": 1.2, "gap": 0.85, "bad": 1.5, "debuff": True, "frenzy_at": 1.0}


def showcase_step(elapsed, length):
    """Which debuff (0 to 5) is on, this many seconds into a showcase round."""
    if length <= 0:
        return 0
    per_debuff = length / len(SHOWCASE_ORDER)
    return max(0, min(len(SHOWCASE_ORDER) - 1, int(elapsed / per_debuff)))
