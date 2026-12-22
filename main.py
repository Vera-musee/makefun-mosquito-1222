# 3 a.m. field notes from the smallest uninvited guest.
from os import environ, makedirs
from os.path import join

SIGHTING = ("3 a.m.,", "behind your headboard,", "right on your ankle")
GRATITUDE = "— thanks for the all-night buffet."


def buzz():
    return " ".join((*SIGHTING, GRATITUDE))


target = environ.get("OUTPUT_DIR") or "/output"
makedirs(target, exist_ok=True)
entry_path = join(target, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as entry_file:
    entry_file.write(buzz() + "\n")
