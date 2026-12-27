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
    Scenario("entry-1", "Art of War", "The First Move",
        "Your battlefield team is ready, but opposing strength and available relocation capacity are still unknown. Some support players have not confirmed their assignments. What should command prioritize?",
        (Choice("Enter without a plan", "This exposes the team before its support and exit options are understood."),
         Choice("Confirm roles and entry triggers", "Establishing roles, contingencies and decision triggers makes either entry strategy more deliberate.", True),
         Choice("Keep everyone outside indefinitely", "Avoiding all contact may waste opportunities. Set a decision trigger and reevaluate.")),
        "A coordinated entry is a decision, not a reflex. Reassess as evidence arrives."),
    Scenario("rein-1", "Unbroken Shield", "The Double Booking",
        "A defender asks for reinforcement while two existing assignments already claim the same available march. Your team has no confirmed spare march. What do you do?",
        (Choice("Promise both assignments", "An unconfirmed commitment can leave both defenders without coverage."),
         Choice("Resolve the conflict and report", "Confirm actual availability, notify the caller and reassign only with coordination.", True),
         Choice("Ignore the new call", "Silence leaves command operating on outdated information.")),
        "Report actual capacity and resolve conflicting assignments before committing."),
    Scenario("intel-1", "Silent Observer", "The Missing Evidence",
        "Two teammates disagree about a buff. One has a current screenshot; the other remembers an older guide. Neither has checked whether the conditions match. What is the strongest next step?",
        (Choice("Use the larger number", "Choosing a favorable value is not verification."),
         Choice("Compare conditions and dates", "Record both observations, check applicability, and leave the value disputed until resolved.", True),
         Choice("Average the two numbers", "An average of incompatible claims creates an unsupported result.")),
        "Confidence depends on evidence, context and freshness, not confidence of delivery."),
    Scenario("spend-1", "Golden Gambit", "The Shiny Distraction",
        "Two hypothetical offers have the same price. One guarantees the item you need; the other advertises a chance at a rare reward but omits its probability. Your current goal requires the guaranteed item. How do you compare them?",
        (Choice("Count the rare reward as certain", "That overstates the second offer's guaranteed value."),
         Choice("Compare guarantees separately", "Calculate known quantities and keep uncertain rewards separate. Consider the stated goal.", True),
         Choice("Assume expensive means better", "Price alone does not establish useful value.")),
        "Separate guaranteed value from uncertain outcomes. Do not invent probabilities."),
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
