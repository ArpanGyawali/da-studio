"""The NEW lines of the episode 02 Shorts (approved 9 Nov 2026), with the TTS input (spoken forms; the episode's
respellings via voice/lines.py) and the A+ delivery: "susp" = A suspense 0.76/0.22/0.75, "calm" = A calm 0.66/0.25/0.75."""
from pathlib import Path

TAKES = Path("/data/gpfs/projects/punim0406/da_shorts/ep02/voice/takes")
SEEDS = [7, 1007, 2007, 3007, 4007, 5007, 6007, 7007]
NARRATOR_F0 = 103.0   # A+ narrator median f0 (voice/README.md, pilot A)
A_TARGET = 175        # build.py: A picks the take nearest this rate at tempo 0.92

LINES = [
    # id, text (captions/script), TTS input or None, delivery
    ("s1a", "Four days before the summit, she turned back.", None, "susp"),
    ("s1b", "Then, day by day, she got more reasons to go back up.", None, "calm"),
    ("s1c", "Four days earlier, she had called it too dangerous.", None, "susp"),
    ("s2a", "For decades, almost everyone stopped here, a few metres below the real top.", None, "calm"),
    ("s2b", "So in 2022, a record crowd came for those few metres.", "So in twenty twenty-two, a record crowd came for those few metres.", "calm"),
    ("s3a", "Two people died on this mountain the same day.", None, "susp"),
    # s3a round 2 (9 Nov): the first takes ran 185-202 wpm; A+ [SLOW] settings (cfg 0.18) + a 165 wpm stretch target
    ("s3a2", "Two people died on this mountain the same day.", None, "slow"),
    ("s3b", "Many people think one avalanche killed them both. It didn't.", None, "susp"),
    ("s3c", "One was famous. The other earned about $345 a month.", "One was famous. The other earned about three hundred and forty-five dollars a month.", "calm"),
    ("s4a", "Four times on top of Everest. Thirty-four years old.", None, "calm"),
    ("s4b", "On 26 September 2022, he was working high on Manaslu, helping others reach the summit.",
     "On the twenty-sixth of September, twenty twenty-two, he was working high on Manaslu, helping others reach the summit.", "calm"),
    ("s5a", "Two ways off the summit. One was the whole point of the trip.", None, "susp"),
]
LINES.append(("s5x", "It has snowed for fifteen days.", None, "susp"))   # Short ⑤ (approved 10 Nov)
# Short ⑤ v2 "YOU are a rope fixer" (approved 10 Nov)
LINES += [
    ("f1", "You are a rope fixer on Manaslu.", None, "susp"),
    ("f2", "It is the morning of the twenty-sixth of September.", None, "calm"),
    ("f3", "Days of snow have buried your ropes.", None, "susp"),
    ("f6", "Below you, the slopes are heavy with new snow.", None, "susp"),
    ("f4", "Today, climbers from almost every team will need them.", None, "calm"),
    ("f5", "Eleven days ago, your team opened the way to the true summit, at night, in waist-deep snow.", None, "calm"),
    ("f7", "Do you go back up, or wait?", None, "susp"),
]
PARAMS = {"calm": (0.66, 0.25, 0.75), "susp": (0.76, 0.22, 0.75), "slow": (0.76, 0.18, 0.75)}
SLOW_TARGET = 165   # wpm after tempo for "slow" lines (tempo 0.80-0.92)
