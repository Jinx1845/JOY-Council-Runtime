"""Original synthetic practice scenarios; no live-game statistics or real player data."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Choice:
    label: str
    feedback: str
    preferred: bool = False


@dataclass(frozen=True)
class Scenario:
    key: str
    discipline: str
    title: str
    situation: str
    choices: tuple[Choice, ...]
    lesson: str


SCENARIOS = (
    Scenario("rally-2", "Art of War", "The Last 21.5 Million",
        "Role: rally setter. Training fixture: rally cap 100M; 78.5M already committed (including setter). Three available fillers have 7.5M, 8M and 7M marches. The third can customize down to 6M. All use the requested troop composition and can arrive before the deadline. Which assignment fills the rally exactly without exceeding its cap?",
        (Choice("7.5M + 8M + 7M", "That totals 22.5M, taking the rally to 101M. Do not assume an oversized march will be handled in a useful way."),
         Choice("7.5M + 8M + 6M", "Correct: 78.5 + 7.5 + 8 + 6 = 100M. Confirm the resized march retains the required layers and arrives in time.", True),
         Choice("7.5M + 7M + 6M", "That reaches 99M and incorrectly assigns two marches to the same third filler.")),
        "Capacity is not the only constraint: check troop composition, arrival and player availability."),
    Scenario("rein-2", "Unbroken Shield", "Nine Million to Spare",
        "Role: reinforcement caller. A player has five march slots: one ghosted, two already reinforcing assigned keeps and two free. Each free march can carry up to 6M. A defender has 9M remaining reinforcement capacity and requests ground. Assume the two free marches can be customized and arrive in time. Fill the request without disrupting existing coverage.",
        (Choice("Send 6M and 3M ground", "Correct: 9M total across the two available slots. The ghost and existing two assignments remain intact.", True),
         Choice("Send two 6M ground marches", "12M exceeds the stated room by 3M. Confirm capacity rather than assume partial acceptance."),
         Choice("Recall one existing rein; send three 3M", "The total fits, but recalling an existing assignment needlessly removes protection elsewhere.")),
        "Track march slots, troop type, remaining receiving capacity and arrival time separately."),
    Scenario("points-2", "War Room", "Winning the Report, Losing the Match",
        "Role: battlefield analyst. Hypothetical estimates in millions of team points: Rally A earns 30 and gives away 35; Rally B earns 18 and gives away 12; holding a building earns 5 uncontested. Only one option is possible before the next decision. Assume comparable reliability, no other objective or follow-on effects. Which improves the score differential most?",
        (Choice("Rally A: 30M earned", "30 - 35 = -5M net. A high gross gain does not establish a favorable trade."),
         Choice("Building: 5M uncontested", "5M net is positive, but under these assumptions Rally B provides 1M more."),
         Choice("Rally B: 18M earned", "Correct: 18 - 12 = +6M net, versus +5M for the building and -5M for A.", True)),
        "Compare net team points and opportunity cost. Real reports require verified scoring rules and objective context."),
    Scenario("port-2", "Masters of Mayhem", "The Last Ports",
        "Role: support coordinator. Training fixture: shared relocation pool has 7 uses remaining. Command reserves 4 for emergency defense and 1 for an upcoming objective. Two optional disruption assignments require 2 and 3 uses respectively. Both are expected to offer comparable benefit; you cannot exceed the reserve policy. What can you approve now?",
        (Choice("Approve only the 2-use assignment", "Correct: 7 - 4 - 1 = 2 discretionary uses. Report the remaining pool after the action.", True),
         Choice("Approve the 3-use assignment", "This leaves 4 uses, one short of the combined 5-use reserve."),
         Choice("Approve both assignments", "Both consume 5, leaving only 2 for a reserve requirement of 5.")),
        "Account for future commitments before spending shared resources. The reserve policy is a scenario assumption, not an official game rule."),
    Scenario("buff-2", "Royal Arsenal", "The Conditional Buff Trap",
        "Role: general analyst. Synthetic ranged attack components only: main general grants +65% when leading an attack and +30% when in a rally. Assistant grants +40% when attacking, but skill compatibility is untested. Assume components add in this exercise and the main general conditions are met in a rally. What subtotal can you report as supported by the fixture?",
        (Choice("135% confirmed", "65 + 30 + 40 = 135, but assistant activation has not been established."),
         Choice("65% confirmed; exclude the rally bonus", "Both main conditions are explicitly met in the fixture, so the 30% should be included."),
         Choice("95% supported; 135% conditional on compatibility", "Correct: 65 + 30 = 95. The additional 40 is a conditional possibility, not a confirmed total.", True)),
        "Separate applicable buffs from unknown compatibility. Never treat a missing value as zero or a hypothetical sum as a real Evony formula."),
    Scenario("spend-2", "Golden Gambit", "The Bottleneck Purchase",
        "Role: account planner. Hypothetical offers: $20 guarantees 10 tokens; $30 guarantees 18 tokens; $25 guarantees 8 tokens plus a random reward of unknown odds. You need 18 more tokens to reach a defined upgrade threshold, have a $35 cap, and each offer can be purchased once. Which reaches the goal at lowest guaranteed cost?",
        (Choice("$20 offer: 10 tokens", "It costs $2 per token but leaves the upgrade 8 tokens short."),
         Choice("$30 offer: 18 tokens", "Correct: it meets the threshold for $30, about $1.67 per guaranteed token, within the stated budget.", True),
         Choice("$25 offer: 8 plus random reward", "The guaranteed quantity is insufficient. Unknown odds cannot justify calling the threshold guaranteed.")),
        "Optimize for the actual upgrade bottleneck, not the apparent size or rarity of a bundle."),
)
BY_KEY = {scenario.key: scenario for scenario in SCENARIOS}


def feedback_for(key: str, index: int) -> tuple[Choice, str]:
    """Return authored feedback; reject unknown scenarios or invalid choice indexes."""
    if key not in BY_KEY:
        raise ValueError("Unknown scenario.")
    scenario = BY_KEY[key]
    if type(index) is not int or not 0 <= index < len(scenario.choices):
        raise ValueError("Invalid choice.")
    return scenario.choices[index], scenario.lesson
