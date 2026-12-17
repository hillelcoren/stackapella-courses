"""Learn your part for rehearsal (docs/courses/choir-part.md in the app's repo): writes
course/plus/choir-part/course.json. A short course for choir members: one piece, O Come, All Ye
Faithful (library), learned on the alto the way a choir member learns a part at home before
rehearsal. Every sung step names the song's own phrases (`exercise.song`), so the notes come with the
song and are placed in the singer's own key and octave, as in the song courses.

    python3 -I tools/chp_course.py && python3 -I tools/coursefmt.py course/plus/choir-part/course.json
"""
import json
import sys
import os
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "course/plus/choir-part/course.json"

BANNED = re.compile(r"\b(stars?|starring|christmas|carols?|advent|festive|season)\b|—", re.I)
# The year-round swap (the coordinator, 2026-11-08): It Is Well with My Soul replaces O Come, All Ye Faithful on
# 2026-12-28, the day the library opens it. Until then the course stays on O Come; CHP_SWAP=1 builds the swapped
# version for checking. Flip SWAP to True with the opening.
SWAP = os.environ.get("CHP_SWAP") == "1"
SONG = "it-is-well" if SWAP else "o-come-all-ye-faithful"
# The singer picks their part (docs/courses/choir-part-sections-plan.md): every song step sings "yours",
# the app resolving it to the pick. A step's own words are the default part's (alto); BY_PART's soprano,
# tenor and bass words replace them where a card speaks about the part's own notes.
PART = "yours"
PARTS = ["soprano", "alto", "tenor", "bass"]
DEFAULT = "alto"
TEMPO = 94
NOTES = "Scored on the notes."
SAFETY = "Sing at an easy, medium-soft volume, not a whisper. If a note sits too high or low, sing it lightly, never louder. Stop if anything tightens or hurts."


def EN(text):
    assert not BANNED.search(text), text
    return {"en": text}


def card(title, detail):
    return {"title": EN(title), "detail": EN(detail)}


def song(phrases, others=False):
    spec = {"template": SONG, "part": PART, "phrases": list(phrases)}
    if others:
        spec["with"] = "others"
    return spec


def learn(headline, cards, visual="harmony", listen=None, by_part=None):
    """by_part: {part: (headline, cards)} for the parts whose words differ from the default's."""
    step = {"kind": "learn", "headline": EN(headline), "steps": [card(*c) for c in cards], "visual": visual, "reviewed": False}
    if listen:
        step["listen"] = listen
    if by_part:
        assert set(by_part) <= set(PARTS) - {DEFAULT}, by_part.keys()
        step["byPart"] = {p: {"headline": EN(h), "steps": [card(*c) for c in cs]} for p, (h, cs) in by_part.items()}
    return step


def hear(phrases, others=False, tempo=None):
    """A learn card's example: the guide sings it (and the others, when asked)."""
    listen = {"song": song(phrases, others), "turn": False}
    if tempo:
        listen["tempo"] = tempo
    return listen


def sing(text, phrases, *, others=False, turn=False, guide=True, tempo=None, measures=NOTES, kind="play", text_by_part=None, **extra):
    exercise = {"song": song(phrases, others), "turn": turn}
    if tempo:
        exercise["tempo"] = tempo
    if not guide:
        exercise["guide"] = False
    exercise.update(extra)
    step = {"kind": kind, "text": EN(text), "exercise": exercise}
    if text_by_part:
        assert set(text_by_part) <= set(PARTS) - {DEFAULT}, text_by_part.keys()
        step["textByPart"] = {p: EN(t) for p, t in text_by_part.items()}
    if kind == "play":
        step["measures"] = EN(measures)
    return step


def wait_for_me(text, phrases, tempo=None):
    exercise = {"song": song(phrases)}
    if tempo:
        exercise["tempo"] = tempo
    return {"kind": "try", "text": EN(text), "exercise": exercise}


# Each unit page's "Did you know?" (docs/seo-lesson-pages-plan.md), read in its source and checked again.
FACTS = {
    "1-hear": {"id": "self-to-other-ratio", "text": EN("In a 1999 study with a synthesized choir, each singer liked their own voice at a narrow level, typically within 2 decibels either way, but levels ranged from about even to 15 decibels louder."), "source": EN("Ternström, JASA (1999)"), "url": "https://europepmc.org/article/MED/10380674"},
    "2-lines": {"id": "not-how-much-but-how", "text": EN("In a 2009 study, advanced pianists practiced a hard three-bar passage. How long they practiced didn't predict how well they played it the next day. What share of their tries they played right did."), "source": EN("Duke, Simmons and Cash, Journal of Research in Music Education (2009)"), "url": "https://doi.org/10.1177/0022429408328851"},
    "3-refrain": {"id": "james-recollect", "text": EN("In 1890 William James wrote that once you almost know a piece by heart, \"it pays better to wait and recollect by an effort from within\" than to look at the book again."), "source": EN("James, The Principles of Psychology (1890), chapter 16, York University Classics in the History of Psychology"), "url": "https://psychclassics.yorku.ca/James/Principles/prin16.htm"},
    "4-ready": {"id": "sleep-on-the-melody", "text": EN("In a 2006 study, people who learned a short piano melody played it more accurately after a night's sleep, with no further practice. The same hours awake brought no significant gain."), "source": EN("Simmons and Duke, Journal of Research in Music Education (2006)"), "url": "https://doi.org/10.1177/002242940605400308"},
}


def lesson(lid, title, steps, **extra):
    fact = {"fact": FACTS[lid]} if lid in FACTS else {}
    return {"id": f"chp-{lid}", "title": EN(title), **fact, **extra, "steps": steps}


# The chord a pianist gives, and the note to find in it: each group's call is the chord sung up
# (do, mi, sol of its key, in steps from the singer's note), its answer one of them.
def from_the_chord(key, sing_degree):
    call = [key, key + 4, key + 7]
    return {"call": call, "sing": [call[sing_degree]], "chord": {"root": key}}


# ---- The song's own words: the cards that speak about the notes, per song and part ----
# O Come, All Ye Faithful (until the swap), and It Is Well with My Soul (Bliss, 1876: the library's it-is-well,
# lines 1 to 4 the verse, 5 to 7 the chorus, where the tune sings "It is well" and holds while the other parts
# answer it). Each part's words read from the template's own notes (the courses lead, 2026-11-08).
OCOME = {
    "hear": ("Now the alto on its own. Follow the words.", [
        ("Its shape", "It starts low and holds, then climbs"),
        ("Under the tune", "Most of the way you sit under the tune. Lost? Find the tune and stay under it."),
    ]),
    "hear_by": {
        "soprano": ("Now the soprano on its own: the tune. Follow the words.", [
            ("Its shape", "It starts on home, dips low on \"all\" and again on \"faithful\", then leaps up and climbs to \"triumphant\""),
            ("The tune", "You carry the tune, the line the others fit around. Lost? Come back in at the next line."),
        ]),
        "tenor": ("Now the tenor on its own. Follow the words.", [
            ("Its shape", "It starts low and holds, climbs to \"faithful\", then stays on that note through most of \"joyful and triumphant\""),
            ("Between alto and bass", "Most of the way you sit under the alto and over the bass. Lost? Find the bass and stay above it."),
        ]),
        "bass": ("Now the bass on its own. Follow the words.", [
            ("Its shape", "It climbs to \"faithful\", then jumps about on \"joyful and triumphant\""),
            ("At the bottom", "You're the lowest line, often on the chord's bottom note. Lost? Listen for the chord and find its bottom note."),
        ]),
    },
    "first": "It starts on the chord's middle note, below the tune",
    "first_by": [
        ("soprano", "It starts on home, the bass's note sung high, at the top of the sound"),
        ("tenor", "It starts on the chord's bottom note, home, an octave under the tune"),
        ("bass", "It starts on the chord's bottom note, home, the lowest note in the sound"),
    ],
    "page": (("Where it holds", "Three notes the same, then up"), ("Above the tune", "At \"faithful\" your line ends above the tune. Hold your note.")),
    "page_by": [
        ("soprano", ("Where it moves", "Two notes the same, then down to \"all\" and back up"), ("Low at the end", "At \"faithful\" the tune falls a fifth to its lowest note, the one you sang on \"all\". Land it lightly.")),
        ("tenor", ("Where it holds", "Three notes the same, then up"), ("Meet the tune", "At \"faithful\" the tune comes down to your note, so you both sing the same note. Hold it steady.")),
        ("bass", ("Where it holds", "Two notes the same, up a third to two more the same, then up a step at a time"), ("Up to \"faithful\"", "Your line climbs to \"faithful\": hold \"faith-\" its full two beats, then step up.")),
    ],
    "find": "On \"-hem\" you slip down a half step to a note from outside the key, just above the second \"O\" and \"to\", then leap up a fourth to a long note above the tune.",
    "find_breath": "Same notes, same pitch, much slower. Take a quick breath from the end of \"O come ye,\" and keep it easy.",
    "find_by": [
        ("soprano", "The line climbs a step at a time to \"Beth-\", then the tune drops a fourth on \"-le-\" and steps down to a long low note on \"-hem\"."),
        ("tenor", "On \"to\" you dip a third to a low note, climb back on \"Bethlehem\", then stay on one note from \"-le-\" to the end, almost seven beats. Keep it steady as the chords change."),
        ("bass", "The line steps up and rocks, drops a third on \"to\", then \"Bethlehem\" jumps: up a third, down a fourth, then up a fourth to a long note."),
    ],
    "find_sing": "Line 3 slowly on the staff, with the guide: watch for the note from outside the key.",
    "find_sing_by": {"soprano": "Line 3 slowly on the staff, with the guide: watch for the drop on \"Bethlehem\".",
                     "tenor": "Line 3 slowly on the staff, with the guide: watch the dip on \"to\" and the long last note.",
                     "bass": "Line 3 slowly on the staff, with the guide: watch the drop on \"to\" and the jumps on \"Bethlehem\"."},
    "refrain": ("The three \"O come, let us adore him\" lines share the words and the same three neighboring notes, in a different order each time. The first drops low on \"him\", the second ends high, and the third drops low again, then goes on to \"Christ the Lord\".", [
        ("Not the tune", "Meanwhile the tune climbs, so you can't just follow it"),
        ("The rests", "Cut \"him\" off short, breathe in the rest, and come in on \"O\" just before the beat"),
    ]),
    "refrain_by": {
        "soprano": ("The three \"O come, let us adore him\" lines build: the second is much the same shape a third higher, and the third starts there, steps down through \"adore him\", then leaps up a fourth to \"Christ the Lord\".", [
            ("Lead the climb", "The alto and tenor stay near their notes while you rise. The climb is yours: let it grow, never push."),
            ("The rests", "Cut \"him\" off short, breathe in the rest, and come in on \"O\" just before the beat"),
        ]),
        "tenor": ("The three \"O come, let us adore him\" lines are each different for you: the first leaps up a fifth on \"us\", to the alto's note, the second stays almost on one note, and the third stays near it, then falls to \"Lord\".", [
            ("Hold your ground", "In the second line the tune climbs while you stay near one note. Don't drift up with it."),
            ("The rests", "Cut \"him\" off short, breathe in the rest, and come in on \"O\" just before the beat"),
        ]),
        "bass": ("The three \"O come, let us adore him\" lines jump for you: the first drops a sixth to a low \"him\", the second starts an octave above it, and the third starts back on the low note.", [
            ("Hear the jump first", "Before line 6, hear its first note in your head: an octave above your last \"him\", on the tenor's note"),
            ("The rests", "Cut \"him\" off short, breathe in the rest, and come in on \"O\" just before the beat"),
        ]),
    },
    "last": "The last line jumps: up a fourth to \"Christ\", up a third to \"Lord\", then down a fifth inside \"Lord\" to a long low note.",
    "last_breathe": "Shorten \"him,\" a little to breathe, then sing \"Christ the Lord\" in one breath",
    "last_ring": "Your long low note is the chord's middle note: listen for it to settle",
    "last_by": [
        ("soprano", "The last line climbs a fourth to \"Christ\", then steps down through \"the Lord\" to a long note on home.", "Your long last note is the chord's bottom note, home: listen for it to settle"),
        ("tenor", "The last line stays put: \"him, Christ the\" on one note, then down a fourth to \"Lord\", on the bass's note: your lowest, held long.", "Hold your low note steady while the chord changes under it. It ends as the chord's top note, sung low."),
        ("bass", "The last line moves down a third to \"Christ\", up a step to \"the\", then down a fifth inside \"Lord\" to a long low note.", "Your long low note is the chord's bottom note, home: listen for the others to settle on it"),
    ],
    "lost": "Keep listening. The rests between lines, like the one after each \"him\", are your way back in.",
}

WELL = {
    "hear": ("Now the alto on its own. Follow the words.", [
        ("Its shape", "Each line starts on the chord's middle note, steps down, and stays low"),
        ("Under the tune", "Most of the way you sit under the tune. Lost? Find the tune and stay under it."),
    ]),
    "hear_by": {
        "soprano": ("Now the soprano on its own: the tune. Follow the words.", [
            ("Its shape", "It steps down to \"river\", climbs on \"attendeth\", then settles on \"way\""),
            ("The tune", "You carry the tune, the line the others fit around. Lost? Come back in at the next line."),
        ]),
        "tenor": ("Now the tenor on its own. Follow the words.", [
            ("Its shape", "Line 1 stays on one note, a step up on \"like\" and back. Line 2 moves around that note, with a half step down on \"rows\" to a note from outside the key"),
            ("Between alto and bass", "Most of the way you sit under the alto and over the bass. Lost? Find the bass and stay above it."),
        ]),
        "bass": ("Now the bass on its own. Follow the words.", [
            ("Its shape", "It holds home, leaps up a fifth on \"river\", walks down, then drops low on \"-eth my\""),
            ("At the bottom", "You're the lowest line, often on the chord's bottom note. Lost? Listen for the chord and find its bottom note."),
        ]),
    },
    "first": "It starts on the chord's middle note, below the tune",
    "first_by": [
        ("soprano", "It starts on the chord's top note, the highest in the sound"),
        ("tenor", "It starts on the chord's top note, sung an octave under the tune"),
        ("bass", "It starts on the chord's bottom note, home, the lowest note in the sound"),
    ],
    "page": (("Where it holds", "Two notes the same, then down a step at a time"), ("Low on \"attendeth\"", "The tune climbs on \"attendeth\" while you hold a low note. Keep it steady.")),
    "page_by": [
        ("soprano", ("Where it moves", "Two notes the same, then down a step at a time to \"river\""), ("Up on \"-tend-\"", "The tune climbs a third on \"-tend-\", then steps down to \"way\". Land it lightly.")),
        ("tenor", ("Where it holds", "One note nearly all the way: a step up on \"like\" and back"), ("Hold it steady", "The chords change around your note: keep it from drifting.")),
        ("bass", ("Where it moves", "Four notes on home, then up a fifth to \"riv-\" and a step at a time down"), ("Low at the end", "On \"-eth my\" you drop to your lowest note, then up a fourth to \"way\".")),
    ],
    "find": "On \"hast\" you step up a half step to a note from outside the key, leap up a third to \"taught\", then on \"to\" step up to another note from outside the key before falling to \"say\".",
    "find_breath": "Same notes, same pitch, much slower. Take a quick breath after \"lot,\" and keep it easy.",
    "find_by": [
        ("soprano", "The tune leaps up a fourth on \"-ev-\", steps down to \"lot\", then leaps up a fourth again to its highest note on \"taught\" and steps down to \"say\"."),
        ("tenor", "You climb to your top note on \"-ev-\" and hold it through \"-er my\", drop a third on \"lot\", then stay near one note while the alto above you moves outside the key."),
        ("bass", "You start high and leap down a fifth on \"-ev-\", climb to \"lot\", walk down a step at a time to \"taught\", hold that note through \"me to\", then leap up a fourth to \"say\"."),
    ],
    "find_sing": "Line 3 slowly on the staff, with the guide: watch for the two notes from outside the key.",
    "find_sing_by": {"soprano": "Line 3 slowly on the staff, with the guide: watch for the leap up to \"taught\".",
                     "tenor": "Line 3 slowly on the staff, with the guide: watch the hold on \"-ev-\" and the drop to \"lot\".",
                     "bass": "Line 3 slowly on the staff, with the guide: watch the leap down on \"-ev-\" and up on \"say\"."},
    "refrain": ("In the chorus the tune sings \"It is well\" and holds, and you answer it with your own \"It is well\", then \"with my soul\" the same way. The last line every part sings together.", [
        ("Count the rest", "The tune goes first: rest four beats, then come in on \"It\" right on the beat"),
        ("Then all together", "\"It is well, it is well with my soul\": every part at once"),
    ]),
    "refrain_by": {
        "soprano": ("In the chorus you go first: \"It is well\", held long on one note while the other parts answer under you, then \"with my soul\" the same way. The last line every part sings together.", [
            ("Hold through the answer", "Five beats on one note: keep it steady while the others move under you"),
            ("Then all together", "\"It is well, it is well with my soul\": every part at once"),
        ]),
        "tenor": ("In the chorus the tune sings \"It is well\" and holds, and you answer it: down a fourth on \"well\", then \"with my soul\" a step at a time down. The last line every part sings together.", [
            ("Count the rest", "The tune goes first: rest four beats, then come in on \"It\" right on the beat"),
            ("Then all together", "\"It is well, it is well with my soul\": every part at once"),
        ]),
        "bass": ("In the chorus the tune sings \"It is well\" and holds, and you answer it up through the home chord: home, its middle note, its top note. Then \"with my soul\" from low back to home. The last line every part sings together.", [
            ("Count the rest", "The tune goes first: rest four beats, then come in on \"It\" right on the beat"),
            ("Then all together", "\"It is well, it is well with my soul\": every part at once"),
        ]),
    },
    "last": "The last line moves in small steps: up a third to \"is\", a step to \"well\", held through \"it is\", down a step on \"well\" and on \"with\", then a step back up on \"my\" and held into a long \"soul\".",
    "last_breathe": "Breathe in the rest before \"It\", then sing the whole line in one breath",
    "last_ring": "Your long last note is the chord's middle note: listen for it to settle",
    "last_by": [
        ("soprano", "The last line climbs: up a third to \"is\", a step to \"well\", held on \"it\", up a third to \"is\", held on \"well\", then a step down on \"with\" and back up home on \"my\", held into a long \"soul\".", "Your long last note is home, the chord's bottom note, sung high: listen for it to settle"),
        ("tenor", "The last line leaps up a fourth to \"is\" and holds through \"well, it\", then down a third on \"is\", a step to \"well\", and one note to a long \"soul\".", "Your long last note is the chord's top note, sung low: hold it steady as the others settle"),
        ("bass", "The last line starts with two notes on home, leaps up a fourth to \"well\", holds through \"it is\", up a step to \"well\", then down an octave on \"with my\" and up a fourth home to a long \"soul\".", "Your long low note is the chord's bottom note, home: listen for the others to settle on it"),
    ],
    "lost": "Keep listening. The rests between lines, like the one before each \"It is well\" in the chorus, are your way back in.",
}

T = WELL if SWAP else OCOME


UNIT1 = {
    "id": "chp-1", "title": EN("Your line in the sound"), "colour": 3,
    "lessons": [
        lesson("1-hear", "Hear your line", [
            learn("Learn a choir part the way it sticks: hear it in the whole sound, then on its own, then sing it with the others.", [
                ("Hear everyone first", "The start of the song, every part"),
                ("Your part", "Pick soprano, alto, tenor or bass: it's set in your own range, and you can change it any time"),
                ("Sing easy", SAFETY),
            ], listen=hear([0, 1], others=True)),
            learn(T["hear"][0], T["hear"][1], listen=hear([0, 1]), by_part=T["hear_by"]),
            wait_for_me("Find the notes of line 1: each one waits until you're on it.", [0]),
            sing("Sing lines 1 and 2. Best with headphones: the guide and the other parts sing around you.", [0, 1], others=True, generous=True, keep="choir-part.first",
                 measures="Scored on the notes. Listen back: could you hear your line inside the chords?"),
        ], strictness="relaxed"),
        lesson("1-first", "Your first note", [
            learn("At rehearsal the pianist plays a chord, and you find your note in it.", [
                ("The chord, then your note", "Hear the chord's bottom, middle and top notes, then sing the one asked for"),
                ("The alto here", T["first"]),
                ("Think before you sing", "Hear the note in your head first, then start right on it"),
            ], visual="echo", by_part={
                p: ("At rehearsal the pianist plays a chord, and you find your note in it.", [
                    ("The chord, then your note", "Hear the chord's bottom, middle and top notes, then sing the one asked for"),
                    (f"The {p} here", where),
                    ("Think before you sing", "Hear the note in your head first, then start right on it"),
                ]) for p, where in T["first_by"]}),
            {"kind": "bullseye", "text": EN("Hear the chord's three notes, then sing the one asked for: the middle note, the top note, then the bottom one."),
             "exercise": {"tempo": 72, "think": 1, "echoes": [from_the_chord(0, 1), from_the_chord(-3, 2), from_the_chord(2, 0)]}},
            sing("Now line 1 starting cold: no guide, the other parts on. Give me my note is there if you need it.", [0], others=True, guide=False, giveNote=True),
        ], strictness="relaxed"),
        lesson("1-page", "Your line on the page", [
            learn("In a choir score your line is one of four. Find it, follow it with the words, and see where it climbs and where it holds.", [
                *T["page"],
                ("Mark your breaths", "Pencil in your score where you'll breathe, so you never run out mid-line"),
            ], visual="phrase", by_part={
                p: ("In a choir score your line is one of four. Find it, follow it with the words, and see where it climbs and where it holds.", [
                    a, b, ("Mark your breaths", "Pencil in your score where you'll breathe, so you never run out mid-line"),
                ]) for p, a, b in T["page_by"]}),
            sing("Read line 1 on the staff and sing it with the guide.", [0], staff={"names": "on", "look": 4}),
            sing("Line 2, the names fainter now: read it and sing it with the guide.", [1], staff={"names": "faint", "look": 4}),
        ], strictness="relaxed"),
        lesson("1-two", "The first two lines", [
            sing("Lines 1 and 2 cold: find your first note, then no guide, just you and the other parts.", [0, 1], others=True, guide=False, giveNote=True),
        ], strictness="relaxed", challenge=True),
    ],
}

UNIT2 = {
    "id": "chp-2", "title": EN("Fix the hard bars"), "colour": 3,
    "lessons": [
        lesson("2-lines", "Two new lines", [
            learn("Learn a new line a little slower, then join it to the next, so the joins get practiced too. The joins are where singers get lost.", [
                ("One line, slower", "Hear it, then sing it back"),
                ("The next line", "The same"),
                ("Then both together", "At speed, with the guide, straight through the join"),
            ], visual="phrase"),
            sing("Hear line 3, a little slower, then sing it back.", [2], turn=True, tempo=72),
            sing("Hear line 4, a little slower, then sing it back.", [3], turn=True, tempo=72),
            sing("Lines 3 and 4 joined, at speed, with the guide.", [2, 3]),
        ]),
        lesson("2-find", "Find the hard bars", [
            learn("Most of a part comes easily. A few bars don't: give them the time.", [
                ("What makes a bar hard", "A jump, a note from outside the key, or your line moving while the others hold"),
                ("This one", T["find"]),
                ("Slow it right down", T["find_breath"]),
            ], visual="phrase", listen=hear([2], tempo=60), by_part={
                p: ("Most of a part comes easily. A few bars don't: give them the time.", [
                    ("What makes a bar hard", "A jump, a note from outside the key, or your line moving while the others hold"),
                    ("This one", this),
                    ("Slow it right down", T["find_breath"]),
                ]) for p, this in T["find_by"]}),
            wait_for_me("Line 3, slowly: each note waits until you're on it.", [2], tempo=60),
            sing(T["find_sing"], [2], tempo=60, staff={"names": "on", "look": 4}, text_by_part=T["find_sing_by"]),
        ]),
        lesson("2-speed", "Up to speed", [
            learn("Slow and clean first, then a little faster each time. A bar you can sing slowly comes at speed; a bar you always rush never does.", [
                ("A little faster", "With the guide"),
                ("Faster again", "Still with the guide"),
                ("Full speed", "No guide, the other parts on, as at rehearsal"),
            ], visual="phrase"),
            sing("Line 3 a little faster, with the guide.", [2], tempo=72),
            sing("Faster again, with the guide.", [2], tempo=84),
            sing("Full speed, the guide off, the other parts on.", [2], others=True, guide=False),
        ]),
        lesson("2-verse", "The verse", [
            sing("The verse at full speed, the guide off: the hard bar where it lives.", [0, 1, 2, 3], others=True, guide=False, giveNote=True),
        ], challenge=True),
    ],
}

UNIT3 = {
    "id": "chp-3", "title": EN("Guide on, guide off"), "colour": 3,
    "lessons": [
        lesson("3-refrain", "The refrain", [
            learn(T["refrain"][0], T["refrain"][1], listen=hear([4, 5, 6]), by_part=T["refrain_by"]),
            sing("Hear line 5, a little slower, then sing it back.", [4], turn=True, tempo=72),
            sing("Line 6 on the staff, a little slower, with the guide: spot what changed.", [5], tempo=72, staff={"names": "faint", "look": 4}),
            sing("The whole refrain at speed, with the guide and the other parts.", [4, 5, 6], others=True),
        ]),
        lesson("3-last", "The last line", [
            learn(T["last"], [
                ("Breathe first", T["last_breathe"]),
                ("Slowly, then faster", "With the guide, then without"),
                ("Ring the last chord", T["last_ring"]),
            ], visual="phrase", by_part={
                p: (head, [
                    ("Breathe first", T["last_breathe"]),
                    ("Slowly, then faster", "With the guide, then without"),
                    ("Ring the last chord", ring),
                ]) for p, head, ring in T["last_by"]}),
            sing("Hear the last line slowly, then sing it back.", [6], turn=True, tempo=60),
            sing("The last line a little faster, with the guide and the chords.", [6], tempo=84, tuning=True),
            sing("The last line at speed, the guide off, the other parts on.", [6], others=True, guide=False, giveNote=True),
        ]),
        lesson("3-away", "The guide steps away", [
            learn("The guide is there to learn from, then to put down. Put it down early: at rehearsal there's no guide in your ear.", [
                ("The whole part", "Every line you've learned, joined"),
                ("The lights fade", "Halfway through your notes stop lighting: keep going by ear"),
            ]),
            sing("The whole part with the guide and the other parts. Halfway, the lights fade.", [0, 1, 2, 3, 4, 5, 6], others=True, lights="fade"),
        ]),
        lesson("3-alone", "Your part, on your own", [
            sing("The whole part, start to end: no guide, the other parts on. Find your first note as you did before; Give me my note is there if you need it.", [0, 1, 2, 3, 4, 5, 6], others=True, guide=False, giveNote=True),
        ], challenge=True),
    ],
}

UNIT4 = {
    "id": "chp-4", "title": EN("Ready for rehearsal"), "colour": 3,
    "lessons": [
        lesson("4-ready", "The morning of", [
            learn("The night before: one run-through at full speed, then rest your voice. The morning of: a short, gentle hum, then your first note.", [
                ("A gentle hum", "Soft and easy, against a quiet drone"),
                ("Then your first note", "Found cold, as at rehearsal"),
            ], visual="steady"),
            {"kind": "wave", "text": EN("Hum a soft, easy, straight \"mm\" on the drone's note, three times: one plain tone, no wave."),
             "exercise": {"tempo": 60, "lead": 2, "step": 0, "lyric": "mm", "drone": {"step": 0},
                          "target": [{"seconds": 5, "kind": "straight"}, {"seconds": 5, "kind": "straight"}, {"seconds": 5, "kind": "straight"}], "generous": True},
             "measures": EN("Scored on how straight the hum stayed: no wave in it.")},
            sing("The refrain cold: no guide, the other parts on.", [4, 5, 6], others=True, guide=False, giveNote=True),
        ]),
        lesson("4-keep", "Don't stop", [
            learn("At rehearsal nobody stops for you. If you get lost, listen, and come back in at the start of the next line.", [
                ("No lights while you sing", "Your notes are shown after the take, not during it"),
                ("Lost?", T["lost"]),
            ]),
            sing("The whole part with the other parts, no guide, nothing lit while you sing. Sing it as you will at rehearsal.", [0, 1, 2, 3, 4, 5, 6], others=True, guide=False, lights="off"),
        ]),
        lesson("4-dress", "Dress rehearsal", [
            learn("What you've just done works for every piece: hear it, find your note, a line at a time, fix the hard bars, put the guide down, and don't stop.", [
                ("Your own section", "Every library song has Learn it step by step, part by part: pick yours"),
                ("Now record it", "The whole part in Sing, with the other three parts"),
                ("Choir groups", "If your director uses Stackapella, a choir group puts the choir's songs in one place, with your part already picked."),
            ]),
            sing("First, the two lines you began with, now on your own. Then hear how far you've come.", [0, 1], others=True, guide=False, giveNote=True, thenAndNow="choir-part.first"),
            {"kind": "record", "text": EN("The dress rehearsal: record your part in Sing, with the other three parts around you."),
             "template": SONG, "singers": 4, "part": PART, "measures": EN("Scored on the notes of your recording.")},
        ], challenge=True),
    ],
}

course = {
    "id": "choir-part",
    "version": 2 if SWAP else 1,
    "reviewed": False,
    "title": EN("Learn your part for rehearsal"),
    "parts": {"template": SONG, "choose": PARTS, "default": DEFAULT},
    "units": [UNIT1, UNIT2, UNIT3, UNIT4],
}

OUT.parent.mkdir(parents=True, exist_ok=True)
# Our host's recorded clips (course/plus/clips.json): a word to start the course, and demonstrations (tools/voices.py).
sys.path.insert(0, str(Path(__file__).resolve().parent))
from voices import place_voices  # noqa: E402
place_voices(course, {"chp-1-hear": {0: ["choir-part.unit-1", "choir-part.blend"]}})
# Short titles over the sung steps' words (tools/headlines.py).
from headlines import place_headlines  # noqa: E402
place_headlines(course, {
    "chp-1-hear": {3: "With the other parts"},
    "chp-1-first": {1: "Find your note in the chord", 2: "Start without the guide"},
    "chp-1-two": {0: "Two lines, no guide"},
    "chp-2-find": {2: "Watch the tricky spot"},
    "chp-3-refrain": {2: "What's different here?"},
    "chp-3-away": {1: "Start to end, with the guide"},
    "chp-3-alone": {0: "Start to end, no guide"},
    "chp-4-ready": {1: "A gentle warm-up hum"},
    "chp-4-keep": {1: "Just like rehearsal"},
    "chp-4-dress": {1: "Where you began", 2: "Record your part"},
})
json.dump(course, open(OUT, "w"), ensure_ascii=False)
