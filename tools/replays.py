"""Lines the replay SVGs show, copied verbatim from real runs on 2026-12-11.

The logs are outside the repo, in ~/.local/share/profile-assets/logs/ (agb.log, aq.log, av.log). Every line here must
appear in its log; "…" marks a cut, and each piece between cuts must appear. Lines starting with "#"
(kind "dim") are captions, not output.
"""

REPLAY_LINES = {
    "agent-build": [
        ("$ agb xcodebuild build -scheme App …", "cmd"),
        ("agb: building in slot app-ef55f16f;…", "out"),
        ("agb: ok slot=app-ef55f16f … build=10.2s …", "ok"),
        ("# first build in a fresh slot", "dim"),
        ("$ cd ../app-feature", "cmd"),
        ("$ agb xcodebuild build -scheme App …", "cmd"),
        ("agb: building in slot app-ef55f16f;…", "out"),
        ("agb: ok slot=app-ef55f16f … build=2.2s …", "ok"),
        ("# new worktree, same warm slot: 10.2s → 2.2s", "dim"),
    ],
    "agent-quay": [
        ("$ aq hold ios-sim", "cmd"),
        ('{"id":"hd_01m9jdz0…","status":"waiting",…', "out"),
        ('…"waiting_for":["mem_pressure"]…', "warn"),
        ("# the Mac is under memory pressure: wait", "dim"),
        ("$ aq status", "cmd"),
        ('{"running":0,"queued":1,"cpu_pct":82,…', "out"),
        ('…"held","devices":[{"type":"ios-device"…', "ok"),
        ('…"held","devices":[{"type":"ios-sim"…', "ok"),
        ('…"held","devices":[{"type":"ios-sim"…', "ok"),
        ("# three agents hold devices, one each", "dim"),
    ],
    "agent-verify": [
        ("$ av start", "cmd"),
        ("执行 1211-01｜…｜4 条规则", "out"),
        ("$ python3 -I …/links-intact/check.py", "cmd"),
        ("孤立文件：从 SKILL.md 顺着链接走不到", "warn"),
        ("$ av end 1211-01", "cmd"),
        ("还没有审视结论，没有结束", "warn"),
        ("# no sign-off yet: av refuses to end", "dim"),
        ("$ av review 1211-01 部分可信 …", "cmd"),
        ("$ av end 1211-01", "cmd"),
        ("部分可信｜要你决定 2｜过 1 跳过 1", "ok"),
    ],
}
