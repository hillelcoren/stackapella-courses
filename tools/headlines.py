"""A step's short title in a generated course: its `headline` (course/format/steps.json), placed by
lesson id and step number, as tools/voices.py places clips, so a course's generator names them in one list. The
step's text still says what to do on its own (the site's lesson pages show it alone); the title sits over it where
the app shows the step in turns. Used by the generated courses before they're written.
"""
import json
from pathlib import Path

# The step kinds whose fields include a headline.
KINDS = json.loads((Path(__file__).resolve().parent.parent / "course/format/steps.json").read_text())["kinds"]
TITLED = {kind for kind, k in KINDS.items() if "headline" in k.get("fields", [])}


def place_headlines(course, headlines):
    """headlines: {lesson id: {step number: title}}. Every place must exist, take a headline and have none yet. A step
    that falls back to another song (its altSong, a whole step) gets the same title there, so its title names no
    song."""
    lessons = {lesson["id"]: lesson for unit in course["units"] for lesson in unit["lessons"]}
    for lid, steps in headlines.items():
        for i, title in steps.items():
            step = lessons[lid]["steps"][i]
            assert step["kind"] in TITLED and "headline" not in step, (lid, i, step["kind"])
            for s in [step] + ([step["altSong"]] if "altSong" in step else []):
                # Right after the kind, as the free course writes it.
                items = list(s.items())
                s.clear()
                s.update(items[:1] + [("headline", {"en": title})] + items[1:])
    return course
