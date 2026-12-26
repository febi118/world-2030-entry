"""Funniest One-Line World Prediction for 2030.

Candidates considered (eerie plausibility / wit / quotability):
1. Fridge judges your midnight snack, watch snitches to your doctor,
   and you still ask AI if you are overreacting. Plausible, but three
   jokes in one line dilute each other.
2. Grandma video-calls from smart glasses to say the robot vacuum is
   looking at her funny. Cute image, weaker as a prediction.
3. "My AI read the terms and says we're fine" replacing "I read the
   terms." Very plausible, but the punchline is a familiar complaint.
4. The doorbell camera as the most trusted family member because it
   remembers who actually visited. Quotable, slightly melancholy
   rather than funny.
5. Couples fighting through their AI assistants, who apologize to
   each other while the humans stay mad. Chosen: AI-mediated
   communication is already creeping into daily life, so outsourcing
   even the apology feels eerily near; the twist lands in the last
   three words, and the line is short enough to quote whole.

Revision: "both humans" instead of "the humans" makes the leftover
grudge unmistakably shared by the couple, not by humanity at large.
"""

import os

LINE = (
    "In 2030, couples will fight through their AI assistants, "
    "who will apologize to each other and leave both humans still mad."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
