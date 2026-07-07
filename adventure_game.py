"""
adventure_game.py

Text-based adventure game for my Python assignment. The setting is a
small research station where something goes wrong with the reactor at
the same time a strange signal starts coming in - the player has to
make a few calls about how to handle both, and the combination of
choices decides which of four endings they get.

Covers what the assignment asked for:
  - display_title() for the welcome message / instructions
  - main() to control the overall flow
  - player name/code name entry, checked with a regex (re module)
  - if/elif/else for the choice menus
  - more than two other functions handling different story beats
  - a list that tracks the player's decisions as they make them
  - a while loop for the scene flow, and another for the replay option
  - a dictionary that maps a combination of decisions to an ending
  - saving name/decisions/ending to a JSON file with the json module

References are at the very bottom of the file.

- Ousmana Tunkara
"""

import re
import json
from datetime import datetime

SAVE_FILE = "adventure_save.json"


def display_title():
    print("=" * 52)
    print("   THE LAST SIGNAL".center(52))
    print("=" * 52)
    print(
        "\nYou're the only technician still awake on Station Halcyon.\n"
        "Two things just went wrong at once: the reactor is throwing\n"
        "warnings, and something out in the dark just started\n"
        "sending a signal on a frequency nobody should know about.\n"
        "\nYou don't have time to deal with both carefully. Whatever\n"
        "you decide in the next few minutes is going to be the story\n"
        "people tell about what happened here.\n"
        "\nAt each choice, type the number next to the option you want\n"
        "and press enter.\n"
    )


def get_player_name():
    # letters, numbers, and spaces only, 2 to 20 characters - just
    # enough to stop someone leaving it blank or pasting something wild
    name_pattern = r"^[A-Za-z0-9 ]{2,20}$"

    while True:
        name = input("Enter your name or a code name: ").strip()
        if re.match(name_pattern, name):
            return name
        print("That doesn't look right - use 2 to 20 letters, numbers, or spaces only.\n")


def reactor_scene(decisions):
    print("\n--- THE REACTOR ---")
    print(
        "The core temperature readout is climbing. You've got two real\n"
        "options before it gets out of hand:\n"
        "  1) Vent the excess plasma manually - fast, but it'll fry the\n"
        "     backup coolant system on this deck for good.\n"
        "  2) Try a manual reactor restart - safer for the station long\n"
        "     term, but it takes longer and you might not finish in time.\n"
    )

    choice = input("What do you do? (1/2): ").strip()

    if choice == "1":
        print("\nYou vent the plasma. The temperature drops immediately,")
        print("but you hear the coolant system groan and go quiet behind you.")
        decisions.append("vented_plasma")
        return "vent"
    elif choice == "2":
        print("\nYou start the slow restart sequence, watching the clock")
        print("and hoping the numbers hold.")
        decisions.append("restarted_reactor")
        return "restart"
    else:
        print("\nYou hesitate too long weighing the options, and the")
        print("system defaults to an emergency vent on its own.")
        decisions.append("vented_plasma")
        return "vent"


def signal_scene(decisions):
    print("\n--- THE SIGNAL ---")
    print(
        "The signal keeps repeating, and now it's starting to sound\n"
        "less like noise and more like a pattern. Command hasn't\n"
        "answered your last three messages.\n"
        "  1) Open a channel and respond to it.\n"
        "  2) Cut communications on that frequency and log it for later.\n"
        "  3) Ignore it completely and focus on the station.\n"
    )

    choice = input("What do you do? (1/2/3): ").strip()

    if choice == "1":
        print("\nYou respond. For a second, nothing. Then the pattern")
        print("changes, like it noticed you.")
        decisions.append("answered_signal")
        return "answered"
    elif choice == "2":
        print("\nYou cut the channel and log the frequency. Whatever it")
        print("was, it's someone else's problem now.")
        decisions.append("cut_signal")
        return "cut"
    else:
        print("\nYou let it run in the background. It never stops, but")
        print("it also never gets any closer to an answer.")
        decisions.append("ignored_signal")
        return "ignored"


def resolve_ending(decisions):
    """
    Turns the two choices the player made into one short key, and uses
    that key to look up which ending they get from the OUTCOMES
    dictionary below. Doing it this way means adding a new ending later
    is just one new dictionary entry, not new branching logic.
    """
    reactor_choice = "vent" if "vented_plasma" in decisions else "restart"

    if "answered_signal" in decisions:
        signal_choice = "answered"
    elif "cut_signal" in decisions:
        signal_choice = "cut"
    else:
        signal_choice = "ignored"

    ending_key = f"{reactor_choice}_{signal_choice}"
    return ending_key


OUTCOMES = {
    "vent_answered": (
        "ENDING: STATIC BLOOM\n"
        "The station is stable, but whatever you answered is still\n"
        "talking, and now it knows your voice. You're alive. You're\n"
        "just not sure you're alone anymore."
    ),
    "vent_cut": (
        "ENDING: QUIET DECK\n"
        "The station holds, the signal is logged and gone. Deck three\n"
        "will be cold for a month without that coolant system, but\n"
        "everyone's breathing. Good enough."
    ),
    "vent_ignored": (
        "ENDING: STILL OUT THERE\n"
        "You saved the station and never answered whatever was calling.\n"
        "Some nights on your next shift, you'll swear you can still hear\n"
        "it, just at the edge of the coolant hum."
    ),
    "restart_answered": (
        "ENDING: SLOW LIGHT\n"
        "The reactor comes back online clean, no damage. But you spent\n"
        "those same careful minutes talking to something that answered\n"
        "back a little too quickly to be a coincidence."
    ),
    "restart_cut": (
        "ENDING: BY THE BOOK\n"
        "Reactor's fine, signal's logged and cut, and Command finally\n"
        "answers your messages an hour later like nothing happened.\n"
        "This is the ending that goes in the report."
    ),
    "restart_ignored": (
        "ENDING: FULL SHIFT\n"
        "You kept the station in one piece and never engaged with the\n"
        "signal at all. It stopped on its own, eventually. You still\n"
        "don't know what it was."
    ),
}


def save_game(name, decisions, ending_key):
    data = {
        "player_name": name,
        "decisions": decisions,
        "ending": ending_key,
        "saved_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    # load whatever's already there so repeated plays build up a history
    # instead of overwriting each other
    try:
        with open(SAVE_FILE, "r") as f:
            history = json.load(f)
            if not isinstance(history, list):
                history = [history]
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    history.append(data)

    with open(SAVE_FILE, "w") as f:
        json.dump(history, f, indent=2)

    print(f"\n(Game data saved to {SAVE_FILE})")


def play_one_round(name):
    decisions = []
    scene = "reactor"

    # walk through the scenes one at a time until there's nothing left
    while scene != "done":
        if scene == "reactor":
            reactor_scene(decisions)
            scene = "signal"
        elif scene == "signal":
            signal_scene(decisions)
            scene = "done"

    ending_key = resolve_ending(decisions)
    print("\n" + "=" * 52)
    print(OUTCOMES[ending_key])
    print("=" * 52)

    save_game(name, decisions, ending_key)


def main():
    display_title()
    name = get_player_name()
    print(f"\nGood luck, {name}.")

    play_again = True
    while play_again:
        play_one_round(name)
        again = input("\nPlay again? (y/n): ").strip().lower()
        play_again = again.startswith("y")

    print(f"\nThanks for playing, {name}. Stay safe out there.")


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------
# References
#
# Python Software Foundation. (2026). re - Regular expression operations.
#   Python 3 documentation. https://docs.python.org/3/library/re.html
#
# Python Software Foundation. (2026). json - JSON encoder and decoder.
#   Python 3 documentation. https://docs.python.org/3/library/json.html
#
# Python Software Foundation. (2026). datetime - Basic date and time
#   types. Python 3 documentation. https://docs.python.org/3/library/datetime.html
#
# Van Rossum, G., Warsaw, B., & Coghlan, N. (2001). PEP 8 - Style guide
#   for Python code. Python Enhancement Proposals.
#   https://peps.python.org/pep-0008/
#
# Real Python. (2024). Building a text adventure game in Python.
#   https://realpython.com/games/
# ---------------------------------------------------------------------
