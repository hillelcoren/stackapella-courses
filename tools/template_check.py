"""Checks every song in templates/ (the app's bundled songs in templates/free, the library in
templates/library) for what a pull request most often breaks, with Python's standard library only:
it parses, has the fields every song needs, its parts are the four SATB voices or the four
barbershop ones (never a mix), each part's notes are in order and inside its own range, every
voicing names real parts and includes the melody, and no number has more than 6 decimal places. The app's full checks (the JSON Schema in
templates/format/template.json, the arrangement review and the sync) run in the Stackapella
repository when a new commit of this one is pinned. Prints one line; exits 1 on any problem.

It also compares each song with the same song at origin/main (or `--since <ref>`): a song whose music
changed under the same version number is a problem, as production's sync refuses it and the deploy
fails (Sakura Sakura, 2026-11-09). The music is what the sync hashes (SyncOfficialTemplates::musicHash):
tempo, key, time signature, pickup, sections, and each part's key, range, melody and guide, breaths
and words included. Skipped when git or the ref isn't there (a shallow CI checkout). The pin's own
check (app:templates:versions, run by content-bump.sh) compares with the pinned commit.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SATB = {"soprano", "alto", "tenor", "bass"}
BARBERSHOP = {"tenor", "lead", "baritone", "bass"}
NEEDS = ["id", "version", "title", "tempo", "key", "timeSignature", "parts"]
PER_BAR = {"4/4": 4, "3/4": 3, "2/4": 2, "6/8": 2, "9/8": 3, "12/8": 4}
problems = []


def check(path):
    where = path.relative_to(ROOT)
    try:
        song = json.loads(path.read_text())
    except ValueError as e:
        problems.append(f"{where}: not JSON ({e})")
        return
    for field in NEEDS:
        if field not in song:
            problems.append(f"{where}: no {field}")
    parts = [p for p in song.get("parts", []) if isinstance(p, dict)]
    keys = [p.get("key") for p in parts]
    if len(set(keys)) != len(keys):
        problems.append(f"{where}: a part key is used twice")
    official = set(keys) <= SATB or set(keys) <= BARBERSHOP
    if not official:
        problems.append(f"{where}: parts {keys}: the four SATB voices or the four barbershop ones (tenor, lead, baritone, bass), never a mix")
    melodies = [p.get("key") for p in parts if p.get("melody") is True]
    if len(melodies) > 1:
        problems.append(f"{where}: more than one part is the melody")
    for part in parts:
        notes = (part.get("guide") or {}).get("notes") or []
        rng = part.get("range")
        if isinstance(rng, dict):
            low, high = rng.get("low", 0), rng.get("high", 127)
        elif isinstance(rng, list) and len(rng) == 2:
            low, high = rng
        else:
            low, high = 0, 127
        end = None
        for note in notes:
            beat, length, pitch = note.get("beat"), note.get("length"), note.get("pitch")
            if not all(isinstance(v, (int, float)) for v in (beat, length, pitch)):
                problems.append(f"{where} {part.get('key')}: a note without a numeric beat, length and pitch")
                break
            if end is not None and beat < end - 1e-6:
                problems.append(f"{where} {part.get('key')}: a note at beat {beat} starts before the one before it ends")
            if not low <= pitch <= high:
                problems.append(f"{where} {part.get('key')}: pitch {pitch} at beat {beat} is outside its range {low} to {high}")
            if note.get("br") and not note.get("lyric"):
                # A breath mark starts a new line in Sing, so it sits on a sung word, never inside a melisma (the app's
                # arrangement check refuses it too: "a phrase starts with no syllable").
                problems.append(f"{where} {part.get('key')}: a breath mark at beat {beat} is on a note with no syllable")
            end = beat + length
        pitches = [n.get("pitch") for n in notes if isinstance(n.get("pitch"), (int, float))]
        if rng is not None and pitches and (low, high) != (min(pitches), max(pitches)):
            problems.append(f"{where} {part.get('key')}: range {low} to {high}, but its notes run {min(pitches)} to {max(pitches)} (the page and the app show the range as the part's lowest and highest notes)")
    long_floats = []

    def walk(value, path):
        if isinstance(value, dict):
            for k, v in value.items():
                walk(v, f"{path}.{k}")
        elif isinstance(value, list):
            for i, v in enumerate(value):
                walk(v, f"{path}[{i}]")
        elif isinstance(value, float) and round(value, 6) != value:
            long_floats.append((path, value))

    walk(song, "")
    if long_floats:
        path, value = long_floats[0]
        problems.append(f"{where}: {len(long_floats)} numbers with more than 6 decimal places, the first {value} at {path}: round them to 6 places (MySQL's JSON column reads longer ones back changed, 90.33333333333333 as 90.33333333333331, and the server's sync then refuses the song)")
    for count, voicing in (song.get("voicings") or {}).items():
        if any(k not in keys for k in voicing):
            problems.append(f"{where}: voicing {count} names a part that doesn't exist")
        if melodies and melodies[0] not in voicing:
            problems.append(f"{where}: voicing {count} leaves out the melody ({melodies[0]})")
    check_meters(song, where)
    check_bar_numbers(song, where)
    check_verified(song, where)
    check_aliases(song, where)
    check_respelling(song, where, parts)
    if "hidden" in song and not isinstance(song["hidden"], bool):
        problems.append(f"{where}: \"hidden\" is true or false")
    check_rights(song, where)


SYLLABLE = re.compile(r"^[a-z']{1,20}$")
SUNG = re.compile(r"^[a-z' ]{1,40}$")


def check_respelling(song, where, parts):
    """sungRespelling (a song not in English sung through English-like respellings, each syllable read by the
    dictionary; Hillel, 2026-11-22): only on a song not in English, each entry a syllable as the words write it
    (lowercased, its "-" and punctuation gone) and how it's sung, each syllable once, and every syllable the parts
    sing there (one missing would be sung on "oo")."""
    if "sungRespelling" not in song:
        return
    entries = song["sungRespelling"]
    if str(song.get("language") or "en").lower().startswith("en"):
        problems.append(f"{where}: sungRespelling is for a song not in English")
        return
    if not isinstance(entries, list) or not entries:
        problems.append(f"{where}: sungRespelling is a list of {{syllable, sung}}")
        return
    seen = set()
    for e in entries:
        if not isinstance(e, dict) or set(e) != {"syllable", "sung"}:
            problems.append(f"{where}: sungRespelling entry {e!r}: just a syllable and how it's sung")
            continue
        syl, sung = e["syllable"], e["sung"]
        if not (isinstance(syl, str) and SYLLABLE.match(syl)) or not (isinstance(sung, str) and SUNG.match(sung)):
            problems.append(f"{where}: sungRespelling {syl!r}: {sung!r}: lowercase letters and apostrophes (sung: and spaces)")
        if syl in seen:
            problems.append(f"{where}: sungRespelling gives {syl!r} twice")
        seen.add(syl)
    sung_here = set()
    for part in parts:
        for note in (part.get("guide") or {}).get("notes") or []:
            if isinstance(note.get("lyric"), str):
                key = re.sub(r"[^a-z']", "", note["lyric"].lower()).strip("'")
                if key:
                    sung_here.add(key)
    missing = sorted(sung_here - seen)
    if missing:
        problems.append(f"{where}: sungRespelling lacks {', '.join(missing[:8])}{' and more' if len(missing) > 8 else ''} (sung on oo)")


def check_meters(song, where):
    """The optional metre changes (frontend's rules, 2026-11-13): after the pickup, strictly increasing, each a known
    metre different from the one before, each on a bar line of the metre before it (bars of 4, 3 and 2 beats, and 6/8's, 9/8's and 12/8's
    of 2, 3 and 4 dotted-quarter beats)."""
    meters = song.get("meters")
    if meters is None:
        return
    if not isinstance(meters, list) or not meters:
        problems.append(f"{where}: meters must be a non-empty list of {{beat, timeSignature}}")
        return
    start, current = song.get("pickupBeats", 0) or 0, song.get("timeSignature")
    for i, m in enumerate(meters):
        beat, sig = (m or {}).get("beat"), (m or {}).get("timeSignature")
        if not isinstance(beat, (int, float)) or sig not in PER_BAR:
            problems.append(f"{where}: meters[{i}] needs a numeric beat and one of {', '.join(PER_BAR)}")
            return
        if beat <= start:
            problems.append(f"{where}: meters[{i}] at beat {beat} must come after the pickup and after the change before it")
            return
        if sig == current:
            problems.append(f"{where}: meters[{i}] repeats the metre before it ({sig})")
        bars = (beat - start) / PER_BAR.get(current, 4)
        if abs(bars - round(bars)) > 1e-6:
            problems.append(f"{where}: meters[{i}] at beat {beat} is not on a bar line of {current}")
        start, current = beat, sig


def check_verified(song, where):
    """verified (optional): {date, source}, the day a song passed a note-by-note check against a named score, and that
    score. Only songs with it are offered in concert emails. Not music: adding it needs no new version."""
    v = song.get("verified")
    if v is None:
        return
    import datetime
    if not isinstance(v, dict) or set(v) != {"date", "source"}:
        problems.append(f"{where}: verified is {{date, source}}, both and nothing else")
        return
    d, src = v.get("date"), v.get("source")
    try:
        ok = isinstance(d, str) and len(d) == 10 and datetime.date.fromisoformat(d).isoformat() == d
    except ValueError:
        ok = False
    if not ok:
        problems.append(f"{where}: verified.date {d!r} is not a real date as YYYY-MM-DD")
    if not isinstance(src, str) or not 1 <= len(src.strip()) <= 300 or len(src) > 300:
        problems.append(f"{where}: verified.source is the score checked against, 1 to 300 characters")


def check_aliases(song, where):
    """aliases (optional): other names a programme or a search might use (the original-language title, a well-known
    translation, first words): 1 to 20 strings of 1 to 200 characters, no repeats. Not music."""
    al = song.get("aliases")
    if al is None:
        return
    if not isinstance(al, list) or not 1 <= len(al) <= 20:
        problems.append(f"{where}: aliases is a list of 1 to 20 names")
        return
    if any(not isinstance(x, str) or not 1 <= len(x.strip()) <= 200 or len(x) > 200 for x in al):
        problems.append(f"{where}: each alias is 1 to 200 characters")
    elif len({x.strip().casefold() for x in al}) != len(al):
        problems.append(f"{where}: aliases repeat a name")


def check_bar_numbers(song, where):
    """The printed score's bar numbers (barNumbers, optional): each entry {beat, bar} says the bar starting at that beat is
    printed bar `bar`, counting on by one from there. Each beat is on a bar line (after the pickup, and as the metre changes),
    the beats go up, and the bars are whole numbers from 1 that never go down: a slow printed bar written here as
    several has its number on each. So the count never goes down either: a bar between two marks of the same number,
    left without its own, would show 1, 2, 1."""
    marks = song.get("barNumbers")
    if marks is None:
        return
    if not isinstance(marks, list) or not marks:
        problems.append(f"{where}: barNumbers must be a non-empty list of {{beat, bar}}")
        return
    pickup = song.get("pickupBeats", 0) or 0
    runs = [(pickup, song.get("timeSignature"))] + [(m.get("beat"), m.get("timeSignature")) for m in song.get("meters") or [] if isinstance(m, dict)]

    def bars_to(end):
        """How many whole bars start before `end`, counted from the pickup through each metre."""
        known = sorted(r for r in runs if isinstance(r[0], (int, float)))
        spans = zip(known, [r[0] for r in known[1:]] + [end])
        return sum(max(0, round((min(stop, end) - start) / PER_BAR.get(sig, 4))) for (start, sig), stop in spans if start < end)

    last_beat, last_bar = None, 0
    for i, m in enumerate(marks):
        beat, bar = (m or {}).get("beat"), (m or {}).get("bar")
        if not isinstance(m, dict) or set(m) != {"beat", "bar"} or not isinstance(beat, (int, float)) or isinstance(bar, bool) or not isinstance(bar, int):
            problems.append(f"{where}: barNumbers[{i}] is {{beat, bar}}, a beat and a whole bar number")
            return
        if bar < 1 or bar < last_bar:
            problems.append(f"{where}: barNumbers[{i}] bar {bar} must be 1 or more and not below the one before")
        if beat < pickup - 1e-6 or (last_beat is not None and beat <= last_beat + 1e-6):
            problems.append(f"{where}: barNumbers[{i}] at beat {beat} must come after the pickup and after the entry before")
        start, sig = max((r for r in runs if isinstance(r[0], (int, float)) and r[0] <= beat + 1e-6), key=lambda r: r[0], default=runs[0])
        bars = (beat - start) / PER_BAR.get(sig, 4)
        if abs(bars - round(bars)) > 1e-6:
            problems.append(f"{where}: barNumbers[{i}] at beat {beat} is not on a bar line")
        elif last_beat is not None and last_bar <= bar < last_bar + bars_to(beat) - bars_to(last_beat) - 1:
            problems.append(f"{where}: barNumbers[{i}] at beat {beat} is bar {bar}, but the bars before it have counted past that: each bar of a run needs its own mark")
        last_beat, last_bar = beat, bar


ROLES = {"music", "words", "translation", "arrangement", "edition"}
COUNTRY = re.compile(r"^[A-Z]{2}$")


def check_rights(song, where):
    """Rights by country (the Stackapella repository's docs/geo-rights-plan.md): an open song names its makers
    (an empty list when all of it is traditional or anonymous) and its first printing, or, known only from a
    manuscript, the year it was made. Missing data would withhold it everywhere."""
    def year(value):
        return isinstance(value, int) and not isinstance(value, bool) and 1000 <= value <= 2100

    makers, printed, made = song.get("makers"), song.get("firstPublished"), song.get("made")
    # Each part page's title is ":song :Part Part", the tune's ":song :Part Part (Melody)", within 60 characters (the
    # app's SongPartViewTest; rounds are titled another way): a longer name goes in aliases.
    names = {"soprano": "Soprano", "alto": "Alto", "tenor": "Tenor", "bass": "Bass", "baritone": "Baritone", "lead": "Lead"}
    if song.get("reviewed") and not song.get("versionOf") and "round" not in (song.get("genre") or []) and isinstance(song.get("title"), str):
        for part in song.get("parts") or []:
            name = names.get(part.get("key"), str(part.get("name") or part.get("key") or ""))
            line = f"{song['title']} {name} Part" + (" (Melody)" if part.get("melody") else "")
            if len(line) > 60:
                problems.append(f"{where}: its part page title \"{line}\" is {len(line)} characters, over 60: put the long name in aliases")
    # Every part ends with the song: the app's rules want each section inside the song (which ends with its last note)
    # and its ArrangementCheck wants the parts to end together (a held last chord where the print rests to the end).
    ends = [max((n.get("beat", 0) + n.get("length", 0) for n in (p.get("guide") or {}).get("notes") or []), default=None)
            for p in song.get("parts") or []]
    ends = [e for e in ends if isinstance(e, (int, float))]
    last = max((s.get("endBeat") for s in song.get("sections") or [] if isinstance(s.get("endBeat"), (int, float))), default=None)
    together = "round" not in (song.get("genre") or [])  # a round's entries end one after another
    if ends and last is not None and ((together and len({round(e, 6) for e in ends}) > 1) or abs(max(ends) - last) > 1e-6):
        problems.append(f"{where}: the parts end at beats {sorted({round(e, 6) for e in ends})} and the last section at {last}: every part ends with the song")
    story = ROOT / "templates" / "library" / "stories" / f"{song.get('id')}.md" if isinstance(song.get("id"), str) else None
    if song.get("reviewed") and not song.get("versionOf") and story is not None and story.exists():
        # A song opens only on top of its reviewed story (ai-voice, 2026-12-10): the song page shows a story only when
        # it is reviewed, and an open song without one loses its page's part links (SongPartViewTest).
        front = story.read_text().split("---")[1] if story.read_text().startswith("---") else ""
        if not re.search(r"^reviewed:\s*true\s*$", front, re.M):
            problems.append(f"{where}: an open song's story ({story.name}) must be reviewed: true first")
    if song.get("reviewed") and makers is None:
        problems.append(f"{where}: an open song needs makers (an empty list if all of it is traditional or anonymous)")
    if song.get("reviewed") and printed is None and made is None:
        problems.append(f"{where}: an open song needs firstPublished (or made, for a song known only from a manuscript)")
    for maker in makers or []:
        if not isinstance(maker, dict) or not isinstance(maker.get("name"), str) or not maker["name"]:
            problems.append(f"{where}: a maker without a name")
            continue
        name = maker["name"]
        if maker.get("role") not in ROLES:
            problems.append(f"{where}: {name}'s role {maker.get('role')!r} isn't one of {', '.join(sorted(ROLES))}")
        if not year(maker.get("died")) and maker.get("died") not in ("living", "unknown"):
            problems.append(f"{where}: {name} died {maker.get('died')!r}: a year, \"living\" or \"unknown\"")
        if "nationality" in maker and not COUNTRY.match(str(maker["nationality"])):
            problems.append(f"{where}: {name}'s nationality {maker['nationality']!r} isn't an ISO 3166 code")
    if printed is not None:
        if not isinstance(printed, dict) or not year(printed.get("year")):
            problems.append(f"{where}: firstPublished needs a year")
        elif "country" in printed and not COUNTRY.match(str(printed["country"])):
            problems.append(f"{where}: firstPublished's country {printed['country']!r} isn't an ISO 3166 code")
    if made is not None and not year(made):
        problems.append(f"{where}: made {made!r} isn't a year")


songs = sorted(p for p in (ROOT / "templates").glob("*/*.json") if p.name != "index.json" and p.parent.name != "format")
for song in songs:
    check(song)



def check_take(path):
    """A take for the landing's lane (templates/free/takes): its song and part exist, and each beat in
    `flat` (a note sung under pitch on purpose, a miss for the lane to show) is where one of the part's
    notes starts. `flat` holds beats, not note numbers. The miss goes on a short passing note, off the
    downbeat, so the song still sounds right to a listener: a long or downbeat note sung flat is the
    sour note people hear first (a musician heard "sweet" in Amazing Grace, 2026-10-30)."""
    where = path.relative_to(ROOT)
    take = json.loads(path.read_text())
    song_path = ROOT / "templates" / "free" / f"{take.get('song')}.json"
    if not song_path.exists():
        problems.append(f"{where}: no song {take.get('song')}")
        return
    song = json.loads(song_path.read_text())
    part = next((p for p in song["parts"] if p.get("key") == take.get("part")), None)
    if not part:
        problems.append(f"{where}: {take.get('song')} has no part {take.get('part')}")
        return
    starts = {n["beat"]: n for n in part["guide"]["notes"]}
    per_bar = PER_BAR.get(song["timeSignature"], 4)
    for beat in take.get("flat") or []:
        note = starts.get(beat)
        if not note:
            problems.append(f"{where}: flat names beat {beat}, where no {take.get('part')} note starts (flat holds beats, not note numbers)")
        elif note["length"] > 1 or abs((beat - song.get("pickupBeats", 0)) % per_bar) < 1e-6:
            problems.append(f"{where}: flat puts the miss on \"{note.get('lyric', '')}\" (beat {beat}), a long or downbeat note; put it on a short passing note")


takes = sorted((ROOT / "templates" / "free" / "takes").glob("*.json"))
for take in takes:
    check_take(take)

index = ROOT / "templates" / "free" / "index.json"
if index.exists():
    listed = json.loads(index.read_text()).get("templates", [])
    for name in listed:
        if not (ROOT / "templates" / "free" / f"{name}.json").exists():
            problems.append(f"templates/free/index.json lists {name}, which isn't there")


def music(song):
    """What the sync hashes, with JSON's own types (2 and 2.0 differ there, as in PHP)."""
    parts = [{k: p.get(k) for k in ("key", "range", "melody", "guide")} if isinstance(p, dict) else {} for p in song.get("parts") or []]
    keep = {k: song.get(k) for k in ("tempo", "key", "timeSignature", "meters", "pickupBeats", "sections")}
    return json.dumps({**keep, "parts": parts}, sort_keys=True)


def check_versions(ref):
    """Each song against the same id at ref: changed music needs a higher version, and none goes down."""
    def git(*args):
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)

    try:
        if git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}").returncode != 0:
            return
    except OSError:
        return
    before = {}
    for name in git("ls-tree", "-r", "--name-only", ref, "--", "templates/free", "templates/library").stdout.split("\n"):
        if name.endswith(".json") and name.count("/") == 2 and not name.endswith("/index.json"):
            try:
                old = json.loads(git("show", f"{ref}:{name}").stdout)
            except ValueError:
                continue
            if isinstance(old, dict) and isinstance(old.get("id"), str):
                # A staged next version (<id>.next.json) is compared with the staged file at ref, never the live one.
                before[(old["id"], name.endswith(".next.json"))] = old
    for path in songs:
        if path.parent.name not in ("free", "library"):
            continue
        try:
            song = json.loads(path.read_text())
        except ValueError:
            continue
        old = before.get((song.get("id"), path.name.endswith(".next.json"))) if isinstance(song, dict) else None
        if not old:
            continue
        was, now = old.get("version", 0), song.get("version", 0)
        where = path.relative_to(ROOT)
        if now < was:
            problems.append(f"{where}: version {now} is below {was} at {ref}")
        elif now == was and music(song) != music(old):
            problems.append(f"{where}: its notes changed at version {now} since {ref}; give it version {now + 1} (production's sync refuses the same version with other notes)")


def check_staged():
    """A staged next version (templates/library/<id>.next.json, the Stackapella repository's staged-version sync): the
    same id as a live song, a higher version than it, and never reviewed (the sync refuses a reviewed staged file)."""
    live = {}
    for path in songs:
        if path.parent.name in ("free", "library") and not path.name.endswith(".next.json"):
            try:
                song = json.loads(path.read_text())
            except ValueError:
                continue
            if isinstance(song, dict):
                live[song.get("id")] = song
    for path in songs:
        if not path.name.endswith(".next.json"):
            continue
        where = path.relative_to(ROOT)
        try:
            song = json.loads(path.read_text())
        except ValueError:
            continue
        if not isinstance(song, dict) or path.name != f"{song.get('id')}.next.json":
            problems.append(f"{where}: a staged file is named after its song's id")
            continue
        if song.get("reviewed"):
            problems.append(f"{where}: a staged next version must not be reviewed (the sync refuses it)")
        if "hidden" in song:
            problems.append(f"{where}: \"hidden\" belongs on the live file, not a staged next version (the sync refuses it)")
        current = live.get(song["id"])
        if current is None:
            problems.append(f"{where}: no live song {song['id']} to stage a next version of")
        elif song.get("version", 0) <= current.get("version", 0):
            problems.append(f"{where}: version {song.get('version')} must be above the live version {current.get('version')}")


check_staged()
since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv[1:-1] else "origin/main"
check_versions(since)

for problem in problems:
    print(problem)
print(f"{len(songs)} songs and {len(takes)} takes checked, {len(problems)} problems.")
sys.exit(1 if problems else 0)
