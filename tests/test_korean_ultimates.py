# -*- coding: utf-8 -*-
"""Every champion's ultimate has its official Korean name.

The Korean client names an ultimate the way the Korean client does: Ahri's R is
"혼령 질주", Darius' is "녹서스의 단두대", and so on. A sweep over the whole
roster, not a spot-check of two or three, because a single ability name that
carries a colon ("소환: 티버", "명령: 충격파") or shares syllables with a
summoner spell ("용의 강림" next to "강타") can silently fall out of the parser
while every other champion still works.

Reads Data Dragon's ko_KR champion data the same way the program does.
"""
import json
import re
import sys
import io
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
import _bootstrap  # noqa: F401 -- puts src/ on the import path

from message_parser import MessageParser
from riot_assets import RiotAssets, fold, has_hangul

results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(f"{'PASS' if cond else 'FAIL'}  {name}{(' -- ' + extra) if extra else ''}")


# --------------------------------------------------- the shipped Korean table
table_path = Path(__file__).resolve().parent.parent / "resources" / "data" / "ultimate_names_ko.json"
table = json.loads(table_path.read_text("utf-8")).get("champions", {})
missing_hangul = [cid for cid, entry in table.items()
                  if not has_hangul(entry.get("ultimate", ""))]
check("shipped Korean ultimate table ships with every champion",
      len(table) >= 160, f"{len(table)} entries")
check("every shipped ultimate name is Hangul", not missing_hangul,
      str(missing_hangul[:5]))
check("shipped table has Ahri = 혼령 질주",
      fold(table.get("Ahri", {}).get("ultimate", "")) == fold("혼령질주"),
      str(table.get("Ahri")))

# ----------------------------------------------------------- live/loaded data
assets = RiotAssets("ko_KR")
try:
    assets.bootstrap()
except Exception as exc:                      # noqa: BLE001 - offline checkout
    print(f"SKIP  Riot data unavailable ({exc})")
    sys.exit(1)

parser = MessageParser(assets)

ult_champions = [(cid, c) for cid, c in assets.champions.items()
                 if c.ultimate is not None and c.ultimate.name]
check("every loaded champion has a Korean ultimate name",
      len(ult_champions) == len(assets.champions)
      and all(has_hangul(c.ultimate.name) for _cid, c in ult_champions),
      f"{len(ult_champions)}/{len(assets.champions)}")
check("Ahri's ultimate is 혼령 질주",
      fold(assets.champions["Ahri"].ultimate.name) == fold("혼령질주"),
      assets.champions["Ahri"].ultimate.name)
check("the caller can ask for any champion's Korean ultimate name",
      assets.korean_ultimate_name("Darius") == assets.champions["Darius"].ultimate.name)

# --------------------------------------------------------------- every champion
failures = []
forms = 0
for champion_id, champion in ult_champions:
    ult = champion.ultimate.name
    compact = ult.replace(" ", "")
    cleaned = re.sub(r"[:/!]+", "", ult).replace("  ", " ").strip()
    lines = [
        ("client cast", f"{champion.name}님이 {ult}를 사용했습니다."),
        ("client cast (을)", f"{champion.name}님이 {ult}을 사용했습니다."),
        ("bare + 사용", f"{champion.name} {ult} 사용"),
        ("no spaces", f"{champion.name} {compact} 사용"),
        ("stated cooldown", f"{champion.name}님의 {ult} - 60초"),
        ("궁 alias", f"{champion.name} 궁 사용"),
        ("궁극기 alias", f"{champion.name} 궁극기 사용"),
        ("R alias", f"{champion.name} R 사용"),
        ("call by name", f"{champion.name} {ult} 1200"),
        ("call by ult alone", f"{ult} 1200"),
    ]
    if cleaned != ult:
        lines.append(("punctuation-free", f"{champion.name} {cleaned} 사용"))
    for label, line in lines:
        forms += 1
        event = parser.parse_line(line)
        if (event is None or event.champion_id != champion_id
                or event.spell_key != "ULT" or event.spell_name != ult):
            failures.append((champion.name, ult, label, line,
                             None if event is None
                             else f"{event.champion_id}/{event.spell_key}/{event.spell_name}"))

check(f"all {len(ult_champions)} champions' Korean ultimate names parse "
      f"({forms} lines)", not failures, f"{len(failures)} failed")
for failure in failures[:20]:
    print("       ", failure)

# ---------------------------------------------- a Korean name with a colon
# The author-prefix stripper takes "<anything>:" for an author; these lines
# must still reach the ultimate after it does.
event = parser.parse_line("(12:04) 애니님이 소환: 티버를 사용했습니다.")
check("Annie's 소환: 티버 survives the colon",
      event is not None and event.champion_id == "Annie"
      and event.spell_key == "ULT" and event.spell_name == "소환: 티버"
      and event.certain,
      "None" if event is None else f"{event.champion_id}/{event.spell_name}")
event = parser.parse_line("홍길동 (오리아나): 오리아나님이 명령: 충격파를 사용했습니다.")
check("Orianna's 명령: 충격파 in an attributed line",
      event is not None and event.champion_id == "Orianna"
      and event.spell_key == "ULT" and event.spell_name == "명령: 충격파",
      "None" if event is None else f"{event.champion_id}/{event.spell_name}")
event = parser.parse_line("쉬바나 용의 강림 사용")
check("Shyvana's 용의 강림 is not misread as Smite",
      event is not None and event.champion_id == "Shyvana"
      and event.spell_key == "ULT" and event.spell_name == "용의 강림",
      "None" if event is None else f"{event.champion_id}/{event.spell_key}")

# ------------------------------------------- the previous guards still hold
check("a bare champion + ult check still starts nothing",
      parser.parse_line("아리 궁") is None
      and parser.parse_line("아리 R") is None
      and parser.parse_line("애니 소환: 티버") is None)
event = parser.parse_line("아리님의 점멸 - 245초")
check("summoner spell parsing is unchanged",
      event is not None and event.champion_id == "Ahri"
      and event.spell_key == "Flash" and event.remaining_seconds == 245)
event = parser.parse_line("아리 점멸 사용")
check("player shorthand 점멸 사용 stays an uncertain timer",
      event is not None and event.spell_key == "Flash" and event.certain is False)

print(f"\n{sum(results)}/{len(results)} checks passed")
sys.exit(0 if all(results) else 1)
