# Text Adventure Game

A branching, text-based adventure game written in **Python**.

Something goes wrong with the reactor at a small research station just as a strange signal
starts coming in. You make a series of calls about how to handle both, and **your combination
of choices decides which of four endings you get**.

## Features

- Player name / code name entry, validated with **regular expressions** (`re`)
- Choice menus driven by `if / elif / else`, with scenes managed by a `while` loop
- A **list** that records every decision you make
- A **dictionary** that maps each combination of decisions to one of four endings
- A **replay** option
- Saves your name, decisions, and ending to a **JSON** file (`json` module)

## Run it

```bash
python3 adventure_game.py
```

No extra packages are needed. It uses only the Python standard library.

## Author

**Ousmana Tunkara** · [GitHub @Kodelack47](https://github.com/Kodelack47)

Licensed under the [MIT License](LICENSE).
