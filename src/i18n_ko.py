"""The Korean catalogue.

One entry per key of :data:`i18n.STRINGS`, and nothing else: no code reads this
module except ``i18n.tr`` when the language is Korean, and a key missing here
falls back to the English string rather than to a blank window. That fallback is
why a gap is not fatal -- and why ``tests/test_korean.py`` compares the two key
sets instead of trusting it.

Written the way a Korean player sees the game, not word for word: League's own
Korean client names are used where the guide draws that client (설정, 영상,
테두리 없음, 연습 게임), and a lane is 탑/정글/미드/원딜/서폿, which is what a
Korean player types in chat.
"""

from __future__ import annotations

KOREAN_STRINGS: dict[str, str] = {
    # -- window titles ---------------------------------------------------
    "app.title": "Flashwatch",
    "app.tray_tooltip": "Flashwatch",
    "app.already_running": (
        "Flashwatch가 이미 실행 중입니다. 오른쪽 아래 알림 영역(화살표 안일 수 "
        "있습니다)에서 아이콘을 찾아보세요. 두 개가 동시에 켜지면 오버레이를 "
        "서로 차지하려 듭니다."
    ),

    # -- game state ------------------------------------------------------
    "game.in_game": "게임 중 ({width}x{height})",
    "game.client_only": "클라이언트 실행 중, 게임 아님",
    "game.absent": "리그 오브 레전드를 찾지 못했습니다",
    "game.live": "게임 중: {mode} · 적 {enemies}명 확인",
    "game.paused_mode": "게임 중: {mode} · 일시정지 (이 모드 꺼짐)",

    # -- game modes ------------------------------------------------------
    "mode.rift": "소환사의 협곡 (랭크·일반·스위프트 플레이)",
    "mode.practice": "연습 게임",
    "mode.aram": "칼바람 나락",
    "mode.arena": "아레나",
    "mode.other": "기타 모드 (URF, 원 포 올, 넥서스 격돌…)",

    # -- start-up / Riot data -------------------------------------------
    "boot.loading": "라이엇 데이터를 불러오는 중...",
    "boot.error": "불러오기 실패: {error}",
    "boot.waiting": "리그 오브 레전드를 기다리는 중...",
    "boot.ocr_unavailable": "OCR을 사용할 수 없습니다: {error}",
    "assets.version": "패치 버전을 확인하는 중...",
    "assets.patch": "패치 {version} - 데이터 불러오는 중 ({locale})",
    "assets.spells": "소환사 주문 {count}개 불러옴",
    "assets.champions": "챔피언 {count}명 불러옴",
    "assets.icons_cached": "아이콘은 이미 저장되어 있습니다",
    "assets.icons_downloading": "아이콘 {count}개 내려받는 중...",
    "assets.icons_progress": "아이콘 {done}/{total}",
    "assets.offline": (
        "Data Dragon에 연결할 수 없고 저장된 데이터도 없습니다. 처음 실행할 "
        "때는 인터넷 연결을 확인해 주세요."
    ),

    # -- overlay ---------------------------------------------------------
    "overlay.enemy_spells": "적 소환사 주문",
    "overlay.ready": "준비",
    "overlay.unlocked": "잠금 해제됨",
    "overlay.unlocked_hint": "Flashwatch - 잠금 해제됨, 끌어서 옮기세요",
    "overlay.waiting": "대기 중...",
    "overlay.nothing_yet": "아직 감지된 주문이 없습니다",
    "overlay.waiting_game": "게임 데이터를 기다리는 중…",

    # -- tray ------------------------------------------------------------
    "tray.overlay": "오버레이 보기",
    "tray.lock": "잠금 (클릭 통과)",
    "tray.test_mode": "테스트 모드: OCR 영역 지정",
    "tray.settings": "설정...",
    "tray.guide": "설치 가이드...",
    "tray.recentre": "표시 위치 초기화",
    "tray.demo": "게임 없이 체험하기",
    "tray.redetect": "채팅 영역 다시 찾기",
    "tray.reset": "타이머 초기화",
    "tray.quit": "종료 (프로그램 닫기)",

    # -- toasts ----------------------------------------------------------
    "notify.zone_saved": "OCR 영역을 저장했습니다 ({width}x{height}).",
    "notify.bar_in_game_only": "게임에 들어가면 표시가 저절로 나타납니다.",
    "notify.demo_ended": (
        "게임이 시작되어 체험을 멈추고, 표시를 다시 클릭 통과 상태로 돌렸습니다."
    ),
    "notify.demo_loading": (
        "라이엇 데이터를 아직 내려받는 중입니다. 몇 초 뒤에 다시 시도해 주세요."
    ),
    "notify.hidden_to_tray": (
        "Flashwatch는 여기서 계속 실행 중입니다. 아이콘을 두 번 눌러 설정을 다시 "
        "열거나, 오른쪽 클릭 후 '종료'로 프로그램을 닫으세요."
    ),

    # -- updates ---------------------------------------------------------
    "update.available": "Flashwatch {version} 버전이 나왔습니다.",
    "update.banner": "새 버전이 있습니다: {version} (지금은 {current}).",
    "update.install": "지금 업데이트",
    "update.notes": "변경 내용 보기",
    "update.skip": "이 버전 건너뛰기",
    "update.downloading": "내려받는 중... {percent}%",
    "update.installing": "설치하는 중...",
    "update.restarting": "업데이트를 설치했습니다. Flashwatch를 다시 시작합니다.",
    "update.restart_manually": (
        "업데이트를 설치했습니다. Flashwatch를 다시 실행해 주세요."
    ),
    "update.failed": "업데이트에 실패했습니다: {error}",
    "update.failed_hint": "새 버전은 배포 페이지에서 직접 내려받을 수 있습니다.",
    "update.read_only": (
        "Flashwatch가 {folder} 폴더에 쓸 수 없습니다. 새 버전을 직접 내려받거나, "
        "프로그램을 직접 만든 폴더로 옮겨 주세요."
    ),
    "update.keeps_settings": (
        "설정과 이미 받은 아이콘은 그대로 남습니다. 실행 파일이 아니라 assets "
        "폴더에 저장되기 때문입니다. 예전 버전은 지워져 파일 하나만 남습니다."
    ),

    # -- control window: shell -------------------------------------------
    "ui.tagline": "화면을 읽어 적 소환사 주문 쿨타임을 알려줍니다",
    "ui.nav_home": "홈",
    "ui.nav_display": "표시",
    "ui.nav_settings": "설정",
    "ui.nav_help": "문제해결",
    "ui.hide_window": "이 창 숨기기",
    "ui.hide_window_tip": (
        "프로그램은 오른쪽 아래 알림 영역에서 계속 실행됩니다. 아이콘을 두 번 "
        "누르면 여기로 돌아옵니다."
    ),
    "ui.quit": "종료 (프로그램 닫기)",
    "ui.quit_rail": "프로그램 종료",
    "ui.pill_in_game": "게임 중",
    "ui.pill_client": "클라이언트 실행 중",
    "ui.pill_waiting": "대기 중",
    "ui.pill_loading": "불러오는 중",
    "ui.pill_error": "문제 발생",
    "ui.pill_demo": "체험",
    "ui.pill_paused": "일시정지",
    "ui.home_headline_paused": "이 모드에서는 일시정지되어 있습니다",
    "ui.home_headline_paused_hint": (
        "이 모드에서는 아무것도 읽지 않고 표시하지도 않습니다. 켜려면 설정 → "
        "게임 모드에서 체크하세요."
    ),
    "ui.debug_roster_reject": "[적 주문이 아님]",
    "ui.state_game": "게임:",
    "ui.state_region": "채팅 영역:",
    "ui.state_ocr": "OCR:",
    "ui.state_timers": "진행 중인 타이머:",
    "ui.state_clock": "추정 게임 시간:",
    "ui.home_headline_idle": "할 일 없음: 게임을 시작하세요",
    "ui.home_headline_idle_hint": (
        "Flashwatch는 백그라운드에서 기다립니다. 인게임 화면이 뜨면 표시가 저절로 "
        "나타나고, 첫 적 주문부터 채워집니다. 지금 모습을 보고 위치를 잡으려면 "
        "표시 → '예시 쿨타임 보기'를 누르세요."
    ),
    "ui.home_headline_live": "지금 채팅을 읽고 있습니다",
    "ui.home_headline_live_hint": (
        "채팅에 뜬 주문마다 카운트다운이 시작됩니다. 직접 누를 키는 없습니다."
    ),
    "ui.home_headline_demo": "체험 모드: 지금 보이는 것은 실제가 아닙니다",
    "ui.home_headline_demo_hint": (
        "표시를 보고 위치를 잡을 수 있도록 예시 쿨타임이 떠 있습니다. 지금은 화면을 "
        "읽지 않으며, 실제 게임이 시작되면 모두 사라집니다."
    ),
    "ui.home_headline_boot": "준비 중",
    "ui.home_headline_boot_hint": (
        "라이엇 데이터(이름과 아이콘)는 처음 실행할 때 한 번만 내려받습니다."
    ),
    "ui.guide_card": "설치 가이드",
    "ui.guide_card_hint": (
        "3분이면 됩니다: 롤 화면 모드, 클라이언트 언어, 채팅 영역 맞추기, 표시 위치."
    ),
    "ui.guide_open": "가이드 열기",

    # -- control window: self-test ---------------------------------------
    "ui.test_card": "테스트",
    "ui.test_hint": (
        "프로그램에 실제 게임 화면 한 장이 들어 있습니다. 테스트는 그 화면을 끝까지 "
        "읽어(채팅 찾기, OCR, 주문 인식) 맞는 타이머를 시작합니다. 게임이 필요 없습니다."
    ),
    "ui.test_run": "테스트 실행",
    "ui.test_again": "테스트 다시 실행",
    "ui.test_running": "이미지를 읽는 중...",
    "ui.test_not_ready": (
        "라이엇 데이터를 아직 불러오는 중입니다. 잠시 뒤 다시 시도해 주세요."
    ),
    "ui.test_pass": "읽기 과정이 정상 동작합니다.",
    "ui.test_fail_region": (
        "이미지에서 채팅을 찾지 못했습니다. 설정 문제가 아니라 영역 감지 쪽 문제입니다."
    ),
    "ui.test_fail_parse": "글자는 읽었지만 주문을 하나도 인식하지 못했습니다.",
    "ui.test_fail_partial": "기대한 주문 일부만 인식했습니다.",
    "ui.test_error": "테스트를 실행할 수 없습니다: {error}",
    "ui.test_detail": (
        "영역 {region}, {lines}줄을 읽어 그중 {chat}줄을 채팅으로 인식, {ms:.0f}ms"
    ),
    "ui.test_hit": "{champion} - {spell}: 타이머 시작 ({time})",
    "ui.test_hit_existing": "{champion} - {spell}: 인식됨, 타이머 이미 진행 중",
    "ui.test_miss": "{champion} - {spell}: 인식하지 못함",
    "ui.test_scope": (
        "이 테스트는 화면을 읽지 않으므로, 내 게임 화면 캡처가 되는지는 확인하지 "
        "못합니다. 그건 게임 중 문제해결 → '채팅 영역 맞추기'로 확인하세요."
    ),
    "ui.copy": "복사",
    "ui.enemies": "확인된 적",
    "ui.ocr_summary": "{runs}회 읽음, {ms:.0f}ms, {skipped:.0f}% 건너뜀",
    "ui.redetect": "채팅 영역 다시 찾기",
    "ui.manual_region": "영역 직접 지정",
    "ui.forget_region": "저장된 영역 지우기",
    "ui.reset_timers": "타이머 초기화",

    # -- control window: zones -------------------------------------------
    "ui.test_mode": "채팅 영역 맞추기",
    "ui.test_mode_tip": (
        "읽는 영역에 사각형을 그립니다. 게임 중에 옮기면 OCR이 그 사각형을 따라가며 "
        "읽은 내용을 보여줍니다."
    ),
    "ui.test_mode_clock": "게임 시간 맞추기",
    "ui.test_mode_clock_tip": (
        "화면 위쪽 경기 시간 위에 사각형을 놓으세요. 적용하면 채팅 타임스탬프로 "
        "추정하지 않고 게임 시간을 직접 읽습니다."
    ),
    "ui.test_mode_scoreboard": "적 맞추기 (스코어보드)",
    "ui.test_mode_scoreboard_tip": (
        "Tab을 누른 채, 적 다섯 명의 초상화 세로줄 위에 사각형을 놓으세요. 초상화를 "
        "이미 받은 아이콘과 비교하고, 세로 위치로 라인을 정합니다."
    ),
    "ui.test_mode_loading": "로딩 화면 맞추기",
    "ui.test_mode_loading_tip": (
        "게임이 로딩되는 동안 적 다섯 명의 가로줄 위에 사각형을 놓으세요. 챔피언 "
        "이름이 적혀 있고, 순서가 라인을 알려줍니다: 탑, 정글, 미드, 원딜, 서폿."
    ),

    # -- control window: display -----------------------------------------
    "ui.show_overlay": "오버레이 표시",
    "ui.locked": "잠김 (클릭 통과)",
    "ui.locked_hint": (
        "잠긴 상태에서는 표시가 클릭을 게임으로 넘기고 포커스를 차지하지 않습니다. "
        "옮기려면 체크를 해제하세요."
    ),
    "ui.borderless_tip": (
        "TIP: 테두리 없음 창 모드로 플레이하세요. 독점 전체 화면에서는 윈도우가 "
        "오버레이 그리기를 막습니다."
    ),
    "ui.display_choose": "원하는 표시를 고르세요",
    "ui.display_choose_hint": (
        "적 팀 표시는 돌아온 주문까지 모두 보여주고, 나머지 셋은 쿨타임 중인 것만 "
        "보여줍니다. 한타 중에 눈이 가장 빨리 읽는 것을 고르세요."
    ),
    "ui.layout_bar": "타임라인",
    "ui.layout_bar_hint": (
        "주문을 쓰면 아이콘이 왼쪽에서 들어와, 돌아올 때 오른쪽 끝에 닿습니다. 숫자를 "
        "읽지 않아도 위치만으로 알 수 있습니다."
    ),
    "ui.layout_cards": "고정 카드",
    "ui.layout_cards_hint": (
        "주문마다 카드 하나, 움직이지 않는 자리에 놓이고 초상화 둘레에 진행 링이 돕니다."
    ),
    "ui.layout_list": "간단 목록",
    "ui.layout_list_hint": (
        "주문마다 한 줄: 챔피언, 주문, 남은 시간, 진행 막대. 가장 읽기 쉽지만 가장 "
        "높습니다."
    ),
    "ui.layout_team": "적 팀",
    "ui.layout_team_hint": (
        "적 다섯 명과 그들이 든 주문을 게임이 스킬을 그리는 방식대로 보여줍니다: "
        "쿨타임 중에는 회색으로 덮여 줄어들고, 돌아오면 평소 모습. 가장 눈에 덜 띄며, "
        "돌아온 주문까지 보여주는 유일한 표시입니다."
    ),
    "ui.team_horizontal": "한 줄로, 화면 가장자리에",
    "ui.team_horizontal_hint": (
        "세로 대신 가로로 나란히, 화면 위나 아래쪽에 두기 좋습니다."
    ),
    "ui.team_timer_below": "아이콘 아래쪽에 시간 표시",
    "ui.team_timer_below_hint": (
        "남은 시간이 아이콘 가운데를 덮지 않고 아래쪽 가장자리에 붙습니다."
    ),
    "ui.team_hide_rested": "쿨타임이 없는 적은 숨기기",
    "ui.team_hide_rested_hint": "적이 주문을 쓰기 전까지 표시가 보이지 않습니다.",
    "ui.hide_unfocused": "게임이 백그라운드일 때 숨기기",
    "ui.hide_unfocused_tip": (
        "테두리 없음 모드에서 브라우저나 디스코드로 전환하면 오버레이가 그 위에 남아 "
        "있었습니다. 이제는 게임을 따라갑니다."
    ),
    "ui.team_rest": "대기 중인 적:",
    "ui.team_rest_hint": (
        "모든 주문이 돌아온 적을 얼마나 흐리게 그릴지. 하나라도 쿨타임이면 항상 "
        "진하게 그립니다."
    ),
    "ui.position": "화면에서의 위치",
    "ui.position_hint": (
        "표시는 원하는 곳 어디든 갑니다. 끌어서 옮기고, 오른쪽 아래 모서리로 크기를 "
        "바꾸세요. 표시마다 위치를 따로 기억합니다."
    ),
    "ui.move_start": "옮기기 / 크기 조절",
    "ui.move_done": "완료, 잠그기",
    "ui.move_active": (
        "잠금 해제됨: 표시를 원하는 곳으로 끌고, 오른쪽 아래 모서리를 당겨 크기를 "
        "바꾼 뒤 다시 와서 잠그세요."
    ),
    "ui.advanced": "고급 설정",

    # -- control window: settings ----------------------------------------
    "ui.language": "클라이언트 언어",
    "ui.language_fr": "프랑스어 (FR 클라이언트)",
    "ui.language_en": "영어 (EN 클라이언트)",
    "ui.language_ko": "한국어 (KR 클라이언트)",
    "ui.modes": "게임 모드",
    "ui.modes_tip": (
        "여기 체크한 모드에서만 Flashwatch가 동작합니다. 다른 모드에서는 아무것도 "
        "읽지 않고 표시하지도 않습니다."
    ),
    "ui.live_client": "게임 데이터 읽기",
    "ui.live_client_tip": (
        "게임이 내 PC에서 컴패니언 앱용으로 공개하는 데이터입니다(라이엇 로컬 API): "
        "모드, 게임 시간, 적 다섯 명과 그들의 주문·레벨·아이템 — 스코어보드에 이미 "
        "보이는 정보뿐입니다. 적마다 쿨타임을 정확히 맞추는 근거이며, PC 밖으로 "
        "나가지 않습니다."
    ),
    "ui.language_tip": (
        "리그 오브 레전드 클라이언트 언어입니다. 채팅에서 어떤 표현을 찾을지, 어떤 "
        "챔피언·주문 이름을 내려받을지 정합니다. 인터페이스도 같은 선택을 따릅니다."
    ),
    "ui.language_reloading": (
        "언어를 바꿨습니다. 라이엇 데이터를 백그라운드에서 다시 불러옵니다."
    ),
    "ui.appearance": "모양",
    "ui.hide_until_in_game": "게임 중에만 표시",
    "ui.hide_until_in_game_tip": (
        "바탕화면과 클라이언트 위에는 표시가 나타나지 않습니다. 인게임 화면이 뜨면 "
        "바로 나타납니다(잠금 해제 중에는 옮길 수 있도록 항상 보입니다)."
    ),
    "ui.bar_when_idle": "대기 중에도 표시 유지",
    "ui.bar_when_idle_hint": (
        "끄면 쿨타임이 없을 때 표시가 완전히 사라집니다. 더 눈에 덜 띄지만, "
        "프로그램이 켜져 있다는 표시도 없습니다."
    ),
    "ui.bar_vertical": "세로 타임라인",
    "ui.bar_vertical_hint": (
        "표시를 화면 옆으로 세웁니다. 쿨타임이 위에서 아래로 흐르고 남은 시간이 "
        "챔피언 옆에 붙습니다. 가로 타임라인과 위치를 따로 기억합니다."
    ),
    "ui.recentre": "제자리로",
    "ui.recentre_tip": (
        "지금 표시를 기본 위치로 돌려놓습니다. 해상도나 모니터를 바꾼 뒤에 쓰면 좋습니다."
    ),
    "ui.demo": "게임 없이 체험하기",
    "ui.demo_hint": (
        "예시 쿨타임이 모든 상태로 떠 있습니다: 방금 사용, 절반, 거의 복구, 이미 "
        "복구. 표시를 비교하고 테마를 시험하고 위치를 잡기에 충분합니다. 실제 게임이 "
        "시작되면 저절로 멈춥니다."
    ),
    "ui.demo_start": "예시 쿨타임 보기",
    "ui.demo_stop": "체험 멈추기",
    "ui.theme": "테마:",
    "ui.theme_dark": "어두운",
    "ui.theme_light": "밝은",
    "ui.theme_neon": "네온",
    "ui.theme_clean": "깔끔하게 (패널 없음)",
    "ui.opacity": "불투명도:",
    "ui.scale": "크기:",
    "ui.timer_font": "타이머 글꼴:",
    "ui.timer_font_auto": "자동",
    "ui.timer_font_tip": (
        "숫자에만 적용되고 이름에는 적용되지 않습니다. 자동은 이 PC에 있는 가장 좋은 "
        "글꼴을 고릅니다: 고정폭 숫자라서 1초마다 숫자가 흔들리지 않습니다."
    ),
    "ui.timer_size": "타이머 크기:",
    "ui.timer_size_tip": (
        "전체 크기와 별개로 카운트다운 크기만 조절합니다. 큰 초상화에 작은 숫자를, "
        "혹은 그 반대로 하고 싶을 때 쓰세요. 줄 높이도 함께 바뀝니다."
    ),
    "ui.sort_by_role": "라인 순서로 정렬",
    "ui.hide_ready": "돌아온 주문은 숨기기",
    "ui.ready_linger": "준비 표시 유지:",
    "ui.ready_linger_tip": (
        "주문이 돌아온 뒤 '준비'를 몇 초 동안 보여줄지. 0이면 돌아오는 즉시 사라집니다."
    ),
    "ui.tracking": "추적",
    "ui.track_summoners": "소환사 주문 (정확)",
    "ui.track_ultimates": "궁극기 (근사값, ~)",
    "ui.chat_calls": "채팅으로 부른 타이머",
    "ui.chat_calls_tip": (
        "팀원이 '정글 점멸 950'이라고 치면 정글러의 타이머가 게임 시간 9:50까지 "
        "시작됩니다. 라인(탑·정글·미드·원딜·서폿)이나 챔피언 이름, 주문, 시간 세 "
        "가지가 모두 있어야 합니다. 시간이 없으면 시작하지 않습니다 — '탑 노플'은 "
        "타이머가 아닙니다. 게임이 아니라 사람이 말한 것이므로 '?'가 붙습니다."
    ),
    "ui.death_recap": "사망 요약 읽기",
    "ui.death_recap_tip": (
        "죽으면 왼쪽 위 패널에 무엇에 맞았는지 나옵니다. 적의 점화나 강타가 있으면 "
        "교전 시작 시점부터 타이머를 시작하고 '?'를 붙입니다(이미 도는 타이머가 있으면 "
        "그대로 둡니다)."
    ),
    "ui.auto_roles": "화면에서 적 라인 읽기",
    "ui.auto_roles_tip": (
        "로딩 화면과 스코어보드 모두 라인 순서로 팀을 나열합니다: 탑, 정글, 미드, "
        "원딜, 서폿. 두 영역은 문제해결 페이지에서 맞춥니다. 끄면 적 목록에서 직접 "
        "고른 라인만 씁니다."
    ),
    "ui.enemy_colour": "빨간 이름만",
    "ui.enemy_colour_tip": (
        "'대기 <챔피언> <주문> - N초'처럼 누구 것인지 말하지 않고 남은 시간만 적은 "
        "줄에만 적용됩니다: 이름 색으로만 구분하기 때문입니다. OCR 확인용으로 직접 "
        "그런 줄을 칠 때는 꺼 두세요. 직접 친 글자는 빨갛지 않습니다. '사용했습니다' "
        "알림은 걸러지지 않습니다: 게임이 적에 대해서만 출력합니다."
    ),
    "ui.cosmic": "영감 룬을 든 적에게 우주적 통찰력 가정",
    "ui.ionian": "게임 데이터가 없을 때: 명석함의 아이오니아 장화 가정",
    "ui.ultimate_note": (
        "궁극기는 스킬 레벨과 재사용 대기시간 감소에 따라 달라집니다. 레벨은 적의 "
        "챔피언 레벨에서, 감소는 아이템에서 계산하고, 룬이 더하는 값은 알 수 없어 ~를 "
        "붙입니다."
    ),
    "ui.notifications": "알림",
    "ui.audio": "소리 켜기",
    "ui.audio_ready": "주문 복구 알림",
    "ui.audio_warn": "미리 알림:",
    "ui.audio_sfx": "소리:",
    "ui.audio_preview": "재생",
    "ui.audio_preview_tip": (
        "주문이 돌아왔을 때 나는 소리를 재생합니다. 목록에서 고르기만 해도 재생되며, "
        "알림이 꺼져 있어도 마찬가지입니다."
    ),

    # -- notification voices ---------------------------------------------
    "sfx.chime": "차임",
    "sfx.bell": "종",
    "sfx.bowl": "싱잉볼",
    "sfx.marimba": "마림바",
    "sfx.harp": "하프",
    "sfx.musicbox": "오르골",
    "sfx.knock": "노크",
    "sfx.tick": "째깍",
    "sfx.fmbell": "메탈 벨",
    "sfx.glass": "유리",
    "sfx.reed": "리드",
    "sfx.clave": "클라베스",
    "sfx.breath": "숨결",
    "sfx.brush": "브러시",
    "sfx.shaker": "셰이커",
    "sfx.hush": "허시",
    "sfx.swoop": "스우프",
    "sfx.droplet": "물방울",
    "sfx.warble": "워블",
    "sfx.vibrato": "비브라토",
    "sfx.pad": "패드",
    "sfx.choir": "합창",

    # -- control window: capture/startup/updates -------------------------
    "ui.capture": "화면 캡처",
    "ui.interval": "간격:",
    "ui.startup": "시작",
    "ui.autostart": "윈도우 시작 시 실행",
    "ui.autostart_note": (
        "프로그램은 게임이 시작되기 전에 켜져 있어야 합니다. 실행 전에 출력된 알림은 "
        "되살릴 수 없습니다. 창 없이 알림 영역에서 시작하며, 작업 관리자의 시작 "
        "프로그램 탭에서 이 항목을 끌 수도 있습니다."
    ),
    "ui.open_window": "실행할 때 창 열기",
    "ui.open_window_tip": (
        "끄면 Flashwatch가 알림 영역에서 바로 시작합니다. 창은 트레이 아이콘을 두 번 "
        "누르면 언제든 열립니다."
    ),
    "ui.open_window_note": (
        "윈도우 시작 시 실행은 이 체크와 관계없이 창을 열지 않습니다. 게임이 시작될 때 "
        "이미 켜져 있게 하려는 것이지, 창을 보려는 것이 아니기 때문입니다."
    ),
    "ui.autostart_failed": (
        "윈도우가 변경을 거부했습니다(보안 정책?). 시작 항목은 바뀌지 않았습니다."
    ),
    "ui.updates": "업데이트",
    "ui.update_check": "시작할 때 확인",
    "ui.update_check_tip": (
        "실행할 때 GitHub에 한 번 요청합니다. 직접 누르기 전에는 아무것도 내려받지 "
        "않고, 새 버전을 알려주기만 합니다."
    ),
    "ui.update_installed": "설치된 버전:",
    "ui.update_check_now": "지금 확인",
    "ui.update_checking": "확인 중...",
    "ui.update_up_to_date": "최신 버전입니다.",
    "ui.update_unavailable": "확인하지 못했습니다 (네트워크 없음?).",
    "ui.update_from_source": "소스에서 실행 중입니다: 교체할 실행 파일이 없습니다.",
    "ui.update_fork": (
        "이 한국어판은 자동 업데이트를 지원하지 않습니다. 새 버전이 나오면 파일을 새로 "
        "받아 설치해 주세요."
    ),
    "ui.team_help": (
        "챔피언은 로딩 화면이나 스코어보드를 읽는 즉시, 또는 첫 주문이 감지될 때 "
        "나타납니다. 여기서 고른 라인이 화면에서 읽은 라인보다 항상 우선합니다."
    ),
    "ui.team_empty": (
        "아직 확인된 적이 없습니다. 첫 주문이 감지되면 저절로 추가됩니다."
    ),

    # -- control window: troubleshooting ---------------------------------
    "ui.help_intro": (
        "타이머가 안 뜨면 거의 항상 세 가지 중 하나입니다: 롤이 테두리 없음 창 모드가 "
        "아니거나, 언어가 클라이언트와 다르거나, 채팅 영역을 잘못 맞췄거나."
    ),
    "ui.chat_area": "채팅 영역",
    "ui.chat_area_hint": (
        "채팅 내용을 보고 저절로 찾습니다. 아래 버튼들은 찾지 못할 때 쓰는 것입니다."
    ),
    "ui.zones": "읽는 영역 맞추기",
    "ui.zones_hint": (
        "버튼마다 화면에 사각형이 뜨고, 게임 중에 옮기면 그 안에서 OCR이 읽는 내용을 "
        "실시간으로 보여줍니다."
    ),
    "ui.diagnostics": "프로그램이 읽는 내용",
    "ui.debug_lines": "OCR이 읽은 줄:",
    "ui.debug_misses": (
        "챔피언 이름은 있는데 이해하지 못한 줄. 게임이 주문 알림을 다른 표현으로 "
        "쓴다면 여기에 나타납니다:"
    ),
    "ui.debug_colour": (
        "읽었지만 빨간 이름이 아니라 적이 아니라고 보고 버린 주문(내 주문 핑, 아군 "
        "주문):"
    ),
    "ui.debug_events": "확정된 이벤트:",

    # -- setup guide -----------------------------------------------------
    "guide.title": "설치 가이드",
    "guide.step": "{total}단계 중 {step}단계",
    "guide.back": "이전",
    "guide.next": "다음",
    "guide.finish": "완료",
    "guide.nav_language": "클라이언트 언어",
    "guide.nav_welcome": "환영",
    "guide.nav_borderless": "테두리 없음 창",
    "guide.nav_layout": "표시 고르기",
    "guide.nav_tune": "조정",
    "guide.nav_place": "위치 잡기",
    "guide.nav_proof": "확인",
    "guide.nav_done": "완료",
    "guide.language_title": "클라이언트 언어",
    "guide.language_lead": (
        "가이드와 오버레이는 리그 오브 레전드 클라이언트와 <b>같은 언어</b>를 씁니다."
    ),
    "guide.language_lead_2": "아래에서 클라이언트 언어를 고르세요.",
    "guide.language_note": "나중에 가이드 설정에서 바꿀 수 있습니다.",
    "guide.language_pick": "리그 오브 레전드 클라이언트 언어를 고르세요",
    "guide.language_fr_name": "Français",
    "guide.language_en_name": "English",
    "guide.language_ko_name": "한국어",
    "guide.language_fr_sub": "프랑스어판",
    "guide.language_en_sub": "영어판",
    "guide.language_ko_sub": "한국어판",
    "guide.welcome_title": "환영합니다",
    "guide.welcome_lead": "<b>연습 게임</b>에서 모든 것을 설정합니다.",
    "guide.welcome_path": (
        "리그 오브 레전드를 실행한 뒤 클라이언트에서 이 순서를 따라가세요:"
    ),
    "guide.welcome_blurb": (
        "소환사의 협곡에서 1~10인 연습 게임으로 좋아하는 챔피언을 익혀 보세요!"
    ),
    "guide.welcome_path_play": "플레이",
    "guide.welcome_path_training": "훈련",
    "guide.welcome_path_tool": "연습 게임",
    "guide.welcome_note": "혼자 하는 연습 공간입니다. 기다리는 사람이 없으니 천천히 하세요.",
    "guide.borderless_step_1": "<b>영상</b> 탭으로 가세요.",
    "guide.borderless_step_2": "<b>창 모드</b>에서 <b>테두리 없음</b>을 고르세요.",
    "guide.borderless_avoid": "피하세요: 전체 화면",
    "guide.borderless_avoid_body": (
        "전체 화면에서는 오버레이가 가려지고 가이드가 동작하지 않을 수 있습니다."
    ),
    "guide.borderless_note": (
        "테두리 없음이면 게임에 그대로 있으면서 오버레이가 제대로 그려집니다."
    ),
    "guide.layout_title": "표시 고르기",
    "guide.layout_lead": (
        "왼쪽에서 표시를 누르세요. <b>결과가 오른쪽 연습 게임 화면에 바로</b> 나타납니다."
    ),
    "guide.layout_note": "표시는 나중에 설정에서 바꿀 수 있습니다.",
    "guide.layout_result": "연습 게임에서의 모습",
    "guide.layout_recommended": "추천",
    "guide.theme_clean": "깔끔하게",
    "guide.tune_title": "조정",
    "guide.tune_lead": "설정을 바꿀 때마다 <b>오른쪽 미리보기가 바로</b> 바뀝니다.",
    "guide.tune_behaviour": "보여줄 것",
    "guide.tune_note": "글꼴을 고르는 것은 카운트다운뿐입니다. 이름은 프로그램 글꼴을 씁니다.",
    "guide.tune_reset": "모두 되돌리기",
    "guide.tune_reset_ask": "이 설정들을 기본값으로 되돌릴까요?",
    "guide.tune_reset_yes": "네, 되돌리기",
    "guide.tune_reset_no": "취소",
    "guide.place_title": "위치 잡기",
    "guide.place_lead": (
        "표시는 <b>화면 어디로든</b> 끌 수 있습니다. 잠금을 풀고 잡아서, 게임 중에 읽기 "
        "좋은 곳에 놓으세요."
    ),
    "guide.place_action": "지금 위치 잡기",
    "guide.place_note": (
        "예시 쿨타임이 잠금 해제된 채 나타납니다. 틀을 끌고, 오른쪽 아래 모서리로 "
        "크기를 바꾸세요. 실제 게임이 시작되는 순간 다시 잠깁니다."
    ),
    "guide.place_anywhere": "혹은 다른 곳에",
    "guide.proof_title": "확인",
    "guide.proof_lead": (
        "프로그램에 실제 게임 화면 한 장이 들어 있습니다. <b>타이머가 나타나면</b> 전체 "
        "과정이 동작하는 것입니다."
    ),
    "guide.proof_action": "테스트 실행",
    "guide.proof_running": "읽는 중...",
    "guide.proof_pass": "화면에서 주문 {count}개를 읽었습니다.",
    "guide.proof_note": (
        "롤에 주입하지 않고, 메모리를 읽지 않으며, 게임에 클릭이나 키 입력을 보내지 "
        "않습니다. 이미 화면에 보이는 픽셀만 읽습니다."
    ),
    "guide.proof_read": "읽음",
    "guide.proof_frame": (
        "아무것도 안 나타났나요? 채팅 영역은 저절로 찾습니다. 엉뚱한 곳을 잡으면 이 "
        "버튼으로 사각형을 그려 직접 맞추고, 아래에서 읽는 내용을 실시간으로 보세요. "
        "문제해결 페이지에 있습니다."
    ),
    "guide.done_title": "모두 끝났습니다!",
    "guide.done_lead": "리그 오브 레전드 클라이언트 설정이 끝났고 준비되었습니다.",
    "guide.done_check_display": "표시 설정 완료",
    "guide.done_check_borderless": "테두리 없음 창",
    "guide.done_check_settings": "설정 적용됨",
    "guide.done_footer": "이 설정은 언제든 <b>설정</b>에서 바꿀 수 있습니다.",

    # -- the League window the guide redraws ----------------------------
    # These are the client's own words, in the Korean client's spelling.
    "guide.shot_chat": "게임 채팅",
    "guide.shot_bar": "타이머",
    "guide.shot_options": "설정",
    "guide.shot_tab_hotkeys": "단축키",
    "guide.shot_tab_camera": "카메라",
    "guide.shot_tab_video": "영상",
    "guide.shot_tab_audio": "소리",
    "guide.shot_tab_interface": "인터페이스",
    "guide.shot_tab_game": "게임",
    "guide.shot_tab_classic": "클래식",
    "guide.shot_tab_coop": "AI 대전",
    "guide.shot_general": "일반",
    "guide.shot_resolution": "해상도",
    "guide.shot_mode": "창 모드",
    "guide.shot_borderless": "테두리 없음",
    "guide.shot_fullscreen": "전체 화면",
    "guide.shot_graphics": "그래픽",
    "guide.shot_quality": "매우 높음",
    "guide.shot_save": "저장",
    "guide.shot_cancel": "취소",
    "guide.shot_play": "플레이",
    "guide.shot_training": "훈련",
    "guide.shot_tutorial": "튜토리얼",
    "guide.shot_practice": "연습 게임",
    "guide.shot_confirm": "확인",

    # -- region picker ---------------------------------------------------
    "picker.hint": "채팅 둘레에 사각형을 그리세요  -  Esc로 취소",

    # -- test-mode frame -------------------------------------------------
    "zone.title": "OCR 영역 (테스트 모드)",
    "zone.name_chat": "채팅",
    "zone.name_clock": "게임 시간",
    "zone.name_scoreboard": "스코어보드 (적)",
    "zone.name_loading": "로딩 화면",
    "zone.clock_read": "읽은 시간: {value}",
    "zone.clock_unreadable": "이 틀 안에서 읽을 수 있는 시간이 없습니다",
    "zone.clock_hint": "화면 위쪽 경기 시간을 틀 안에 맞추세요 (mm:ss).",
    "zone.scoreboard_hint": (
        "Tab을 누른 채 적 초상화 다섯 개의 세로줄을 맞추세요 (위에서 아래: 탑, 정글, "
        "미드, 원딜, 서폿)."
    ),
    "zone.loading_hint": (
        "로딩 화면에서 적 다섯 명의 가로줄을 맞추세요 (왼쪽에서 오른쪽: 탑, 정글, 미드, "
        "원딜, 서폿)."
    ),
    "zone.roles_read": "인식된 라인: {roles}",
    "zone.roles_none": "이 틀 안에서 챔피언을 인식하지 못했습니다",
    "zone.searching": "찾는 중",
    "zone.fixed": "영역 고정됨",
    "zone.header": "테스트 모드  -  {width}x{height} @ {x},{y}  ({state})",
    "zone.rows": "{rows}줄 읽음, {chat}줄을 채팅으로 인식",
    "zone.last_chat": "마지막 채팅 줄: {line}",
    "zone.no_chat": "아직 읽은 채팅 줄이 없습니다",
    "zone.keys": (
        "가장자리 = 옮기기/크기  -  방향키 = 1px  -  Shift+방향키 = 10px  -  "
        "Ctrl+방향키 = 크기"
    ),
    "zone.apply": "적용",
    "zone.cancel": "취소",
}
