"""A real person's clips in a generated course (course/plus/clips.json, README "Clips"), placed by lesson id and step
number so a course's generator names them in one list, beside its lessons. Used by the generated courses before
they're written.

- `voice`: a learn, try or play step's clips of a person, each an extra (course/format/steps.json, kinds.learn): it
  plays once a take is accepted, and until then the step is as it was.
- `model`: a self-check's model, sung by a person once a take is accepted; until then its own notes.
"""

VOICED = ("learn", "try", "play")


def place_voices(course, voices=None, models=None):
    """voices: {lesson id: {step number: [slot, ...]}}; models: {lesson id: {step number: slot}}. Every place must exist."""
    lessons = {lesson["id"]: lesson for unit in course["units"] for lesson in unit["lessons"]}
    for lid, steps in (voices or {}).items():
        for i, slots in steps.items():
            step = lessons[lid]["steps"][i]
            assert step["kind"] in VOICED, (lid, i, step["kind"])
            assert slots and all(s.startswith(course["id"] + ".") for s in slots), (lid, i, slots)
            # Right after the kind, as the free course writes it.
            items = list(step.items())
            step.clear()
            step.update(items[:1] + [("voice", list(slots))] + [kv for kv in items[1:] if kv[0] != "voice"])
    for lid, steps in (models or {}).items():
        for i, slot in steps.items():
            step = lessons[lid]["steps"][i]
            assert step["kind"] == "selfcheck" and slot.startswith(course["id"] + "."), (lid, i, slot)
            step["exercise"]["model"]["clip"] = slot
    return course
