# -*- coding: utf-8 -*-
"""Korean interface and Korean chat.

Two things are checked, because they fail in different ways and one is not
evidence for the other:

* **the catalogue** -- every key translated, and every placeholder preserved. A
  missing Korean string falls back to English silently, which is exactly the
  kind of gap nobody notices until a Korean user is looking at an English
  sentence in the middle of a Korean window;
* **the chat** -- the client's Korean sentences, parsed the way the French and
  English ones are tested. Spell names come from Data Dragon's ko_KR files, so
  the test downloads the same data the program does.

The last block reads a rendered Korean chat line through the real OCR engine,
which is the only part that can catch "the parser is right but the recogniser
cannot see Hangul".

Each check is a standalone script run as ``python tests/test_korean.py``.
"""
import sys, io, os, re, threading

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
import _bootstrap  # noqa: F401 -- puts src/ on the import path

results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(f"{'PASS' if cond else 'FAIL'}  {name}{(' -- ' + extra) if extra else ''}")


# ---------------------------------------------------------------- catalogue
import i18n
from i18n import ENGLISH, KOREAN, STRINGS, KOREAN_STRINGS, tr

missing = sorted(set(STRINGS) - set(KOREAN_STRINGS))
extra = sorted(set(KOREAN_STRINGS) - set(STRINGS))
check("every interface string has a Korean version", not missing, str(missing[:6]))
check("and the Korean file invents no keys", not extra, str(extra[:6]))

PLACEHOLDER = re.compile(r"\{(\w+)")
mismatched = {}
for key, (_fr, en) in STRINGS.items():
    korean = KOREAN_STRINGS.get(key, "")
    if set(PLACEHOLDER.findall(en)) != set(PLACEHOLDER.findall(korean)):
        mismatched[key] = (sorted(set(PLACEHOLDER.findall(en))),
                           sorted(set(PLACEHOLDER.findall(korean))))
check("placeholders survive translation", not mismatched, str(mismatched)[:300])

# A Korean string left equal to the English one is either a product name or a
# forgotten line. The list is explicit so the second cannot hide.
SAME_ON_PURPOSE = {
    "app.title", "app.tray_tooltip",
    # A language names itself the same way whoever is reading.
    "guide.language_fr_name", "guide.language_en_name", "guide.language_ko_name",
    # The one abbreviation Korean spells the same way.
    "ui.state_ocr",
}
same = {key for key in STRINGS
        if KOREAN_STRINGS.get(key) == STRINGS[key][1]}
check("nothing was left in English by accident", same <= SAME_ON_PURPOSE,
      str(sorted(same - SAME_ON_PURPOSE)))

i18n.set_language(KOREAN)
check("Korean is served in Korean", tr("ui.nav_settings") == "설정", tr("ui.nav_settings"))
check("formatting works in Korean",
      tr("game.in_game", width=1920, height=1080) == "게임 중 (1920x1080)",
      tr("game.in_game", width=1, height=1))
check("the ready label is Korean", tr("overlay.ready") == "준비", tr("overlay.ready"))

# ---------------------------------------------------------------- the chat
from riot_assets import RiotAssets
from message_parser import MessageParser, looks_like_chat_line
from timer_manager import TimerManager, PRIME_FRAMES
from settings import Settings, DEFAULTS

assets = RiotAssets("ko_KR")
try:
    assets.bootstrap()
except Exception as exc:                      # noqa: BLE001 - offline checkout
    print(f"SKIP  Riot data unavailable ({exc})")
    sys.exit(1)

parser = MessageParser(assets)

flash = assets.spells["Flash"].name            # 점멸
tp = assets.spells["Teleport"].name            # 순간이동
smite = assets.spells["Smite"].name            # 강타
ahri_ult = assets.champions["Ahri"].ultimate.name

check("Data Dragon's Korean spell names are used",
      (flash, tp, smite) == ("점멸", "순간이동", "강타"), f"{flash}/{tp}/{smite}")

CASES = [
    # (line, champion, spell key, is it certain?)
    ("(12:04) 다리우스님이 점멸을 사용했습니다.", "Darius", "Flash", True),
    ("다리우스님이 점멸을 사용했습니다.", "Darius", "Flash", True),
    ("아리님이 점멸을 사용하였습니다.", "Ahri", "Flash", True),
    # the client attributes the ping, and the name sits in front of the sentence
    ("홍길동 (아리): 아리님이 점멸을 사용했습니다.", "Ahri", "Flash", True),
    ("홍길동(아리)님이 점멸을 사용했습니다.", "Ahri", "Flash", True),
    # two-word champion names
    ("리 신님이 점멸을 사용했습니다.", "LeeSin", "Flash", True),
    ("미스 포츈님이 회복을 사용했습니다.", "MissFortune", "Heal", True),
    # a champion whose name ends in a particle-looking syllable
    ("마스터 이님이 점멸을 사용했습니다.", "MasterYi", "Flash", True),
    # ultimates are named, as in the other languages
    ("(12:04) 아리 혼령 질주를 사용했습니다.", "Ahri", "ULT", True),
    ("아리 혼령질주 사용", "Ahri", "ULT", False),   # no space, player shorthand
    # official ultimate names that carry a colon or collide with a summoner
    # spell's neighbourhood
    ("애니님이 소환: 티버를 사용했습니다.", "Annie", "ULT", True),
    ("오리아나님이 명령: 충격파를 사용했습니다.", "Orianna", "ULT", True),
    ("쉬바나 용의 강림 사용", "Shyvana", "ULT", False),
    # a subject particle instead of the honorific
    ("엘리스가 점멸을 사용했습니다", "Elise", "Flash", True),
    # a player's shorthand: starts a timer, but an uncertain one
    ("엘리스 점멸 사용", "Elise", "Flash", False),
]

for line, champion, spell, certain in CASES:
    event = parser.parse_line(line)
    ok = (event is not None and event.champion_id == champion
          and event.spell_key == spell and event.certain == certain)
    check(f"parse {line!r}", ok,
          f"{event.champion_id}/{event.spell_key}/{event.certain}" if event else "None")

WAIT_CASES = [
    ("아리님의 점멸 - 245초", "Ahri", "Flash", 245),
    ("아리 점멸 245초", "Ahri", "Flash", 245),
    ("(12:04) 홍길동 (아리): 아리님의 점멸 - 2O5초", "Ahri", "Flash", 205),
    ("다리우스님의 점멸: 12초", "Darius", "Flash", 12),
    ("(14:23) 홍길동(아리)님이 점멸 - 30초", "Ahri", "Flash", 30),
]
for line, champion, spell, seconds in WAIT_CASES:
    event = parser.parse_line(line)
    ok = (event is not None and event.champion_id == champion
          and event.spell_key == spell
          and event.remaining_seconds == seconds)
    check(f"stated cooldown {line!r}", ok,
          f"{event.champion_id}/{event.spell_key}/{event.remaining_seconds}"
          if event else "None")

# What must not produce a timer.
for line in [
    "다리우스님이 점멸 - 사용 가능",      # up, not down
    "다리우스님이 점멸을쓰지않았습니다",   # not the client's wording
    "ㅋㅋㅋ 점멸 아직 있음",               # ordinary chat about a spell
    "다리우스님이 점멸을 사용했습니다. 화이팅",  # a sentence, not the ping
    # a bare champion + spell with no usage wording and no stated seconds is a
    # check, not a cast: it must not start a timer
    "(12:04) 아리 점멸",
    "다리우스 점멸",
    "(12:04) 엘리스 점멸",
    "적 엘리스 점멸",
    "아리 궁",
    "아리 R",
]:
    check(f"no timer from {line!r}", parser.parse_line(line) is None)

# Ordinary player chat is still chat, for locating the chat box.
check("a Korean cast line reads as chat",
      looks_like_chat_line("(12:04) 다리우스님이 점멸을 사용했습니다."))
check("a Korean line with no timestamp reads as chat",
      looks_like_chat_line("다리우스님이 점멸을 사용했습니다."))
check("scenery noise does not read as chat", not looks_like_chat_line("아리"))

# ------------------------------------------------------- timers called in chat
CALLS = [
    ("정글 점멸 950", "role", "JUNGLE"),
    ("미드 순간이동 1030", "role", "MID"),
    ("탑 플 950", "role", "TOP"),
    ("아리 점멸 950", "champion", "Ahri"),
    ("아리 궁 1200", "champion", "Ahri"),
    ("아리 혼령질주 1200", "champion", "Ahri"),
    ("혼령질주 1200", "champion", "Ahri"),
    ("미드 혼령질주 1200", "champion", "Ahri"),
]
for line, kind, value in CALLS:
    event = parser.parse_line(line)
    ok = event is not None and event.is_call and event.source == "call"
    if kind == "role":
        ok = ok and event.target_role == value
    else:
        ok = ok and event.champion_id == value
    check(f"call {line!r}", ok,
          f"{event.target_role}/{event.champion_id}/{event.spell_key}"
          if event else "None")

# ------------------------------------------------------------- with a roster
# The game's own feed says who is playing: an ally is never an enemy cooldown,
# and a bent name resolves to the closest enemy.
parser.set_roster({"Ahri": {"Flash", "Heal"}, "Darius": {"Flash", "Smite"}},
                  allies=("Jinx",))
event = parser.parse_line("아리님이 점멸을 사용했습니다.")
check("an enemy resolves with the roster up", event is not None
      and event.champion_id == "Ahri")
event = parser.parse_line("짐크스님이 점멸을 사용했습니다.")
check("an ally never becomes an enemy timer", event is None)
event = parser.parse_line("다리우스님이 강타을 사용했습니다.")
check("a misread spell resolves against the roster", event is not None
      and event.champion_id == "Darius" and event.spell_key == "Smite",
      f"{event.spell_key}" if event else "None")
parser.set_roster(None)

# ------------------------------------------------------------------- timers
settings = Settings.__new__(Settings)
settings._path = None
settings._lock = threading.RLock()
settings._data = dict(DEFAULTS)
settings._data["assume_cosmic_insight"] = False
settings._data["assume_ionian_boots"] = False
settings.save = lambda: None

tm = TimerManager(assets, settings)
for _ in range(PRIME_FRAMES):
    tm.note_frame()
tm.handle_events(parser.parse_lines(["(12:04) 다리우스님이 점멸을 사용했습니다."]))
timer = next((t for t in tm.snapshot() if t.spell_key == "Flash"), None)
check("a Korean cast starts a timer", timer is not None)
if timer:
    check("with the enemy and the Korean spell name",
          timer.champion_id == "Darius" and timer.spell_name == "점멸",
          f"{timer.champion_id}/{timer.spell_name}")
    check("and a full cooldown", abs(timer.duration - 300) < 1,
          f"duration={timer.duration}")

for _ in range(10):
    tm.handle_events(parser.parse_lines(["(12:04) 다리우스님이 점멸을 사용했습니다."]))
check("re-reading the line does not duplicate it", tm.active_count() == 1,
      str(tm.active_count()))

tm.handle_events(parser.parse_lines(["아리님의 점멸 - 245초"]))
stated = next((t for t in tm.snapshot() if t.champion_id == "Ahri"), None)
check("a Korean stated cooldown is exact", stated is not None
      and abs(stated.remaining() - 245) < 2,
      f"{stated.remaining():.0f}s" if stated else "None")

# ---------------------------------------------------------------------- OCR
# The end of the chain: pixels in, a timer out. Skipped only when the engine or
# a Korean font is missing, and it says so rather than passing quietly.
def _korean_font():
    from pathlib import Path
    candidates = [
        Path("C:/Windows/Fonts/malgun.ttf"),
        Path("/usr/share/fonts/truetype/nanum/NanumGothic.ttf"),
        Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"),
        Path("/usr/share/fonts/opentype/noto/NotoSansCJKkr-Regular.otf"),
        Path("/System/Library/Fonts/AppleSDGothicNeo.ttc"),
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


font_path = _korean_font()
if font_path is None:
    print("SKIP  no Korean font on this machine; OCR block not run")
else:
    try:
        import types
        for name in ("win32gui", "win32con", "win32process", "win32api"):
            if name not in sys.modules:
                try:
                    __import__(name)
                except ImportError:
                    stub = types.ModuleType(name)
                    stub.error = OSError
                    sys.modules[name] = stub
        import numpy as np
        from PIL import Image, ImageDraw, ImageFont
        import ocr

        engine = ocr.OcrEngine()
        engine.load()
        model = ocr.ocr_model_dir() / ocr.KOREAN_REC_MODEL
        check("the Korean recognition model ships with the program", model.exists(),
              str(model))
        check("and it is the one a Korean client loads", engine.model == "korean",
              engine.model)

        line = "(12:04) 다리우스님이 점멸을 사용했습니다."
        font = ImageFont.truetype(str(font_path), 22)
        image = Image.new("RGB", (760, 40), (16, 18, 24))
        ImageDraw.Draw(image).text((6, 6), line, font=font, fill=(235, 235, 235))
        # PIL is RGB; the engine takes BGR, the way cv2 and mss deliver frames.
        frame = np.array(image)[:, :, ::-1].copy()

        rows, _ms = engine.read_rows(frame)
        text = " ".join(read for read, _box in rows)
        check("the OCR reads Hangul", "다리우스" in text and "점멸" in text, text)
        event = parser.parse_line(text)
        check("and the line becomes a timer", event is not None
              and event.champion_id == "Darius" and event.spell_key == "Flash",
              f"{event.champion_id}/{event.spell_key}" if event else "None")

        # Switching the client language switches the recogniser: the Korean model
        # reads Latin noticeably worse than the built-in one, and an English or
        # French client must not be left with it.
        i18n.set_language(ENGLISH)
        engine.reload()
        check("an English client gets the built-in model",
              engine.model == "builtin", engine.model)
        i18n.set_language(KOREAN)
    except ImportError as exc:
        print(f"SKIP  OCR engine not installed ({exc})")

print(f"\n{sum(results)}/{len(results)} checks passed")
sys.exit(0 if all(results) else 1)
