"""What the project cards show, copied from real runs on 2026-12-11.

The run logs are outside the repo, in ~/.local/share/profile-assets/logs/ (agb.log, aq.log, av.log).
Every line in "lines" must appear in its log; "…" marks a cut, and each piece between cuts must appear.
"metric" and "caption" are summaries of those lines, not output.
"""

CARDS = {
    "agent-build": {
        "log": "agb.log",
        "lines": [
            ("$ agb xcodebuild build …", "cmd"),
            ("agb: ok … build=10.2s …", "out"),
            ("$ cd ../app-feature", "cmd"),
            ("agb: ok … build=2.2s …", "out"),
        ],
        "metric": "10.2s → 2.2s",
        "caption": "new worktree, same warm slot",
    },
    "agent-quay": {
        "log": "aq.log",
        "lines": [
            ("$ aq hold ios-sim", "cmd"),
            ('"waiting_for":["mem_pressure"]', "out"),
            ("$ aq status", "cmd"),
            ('"status":"held","devices":[…', "out"),
        ],
        "metric": "1 device : 1 agent",
        "caption": "3 holds at once, one device each",
    },
    "agent-verify": {
        "log": "av.log",
        "lines": [
            ("$ av end 1211-01", "cmd"),
            ("还没有审视结论，没有结束", "out"),
            ("$ av review 1211-01 部分可信 …", "cmd"),
            ("部分可信｜要你决定 2｜过 1 跳过 1", "out"),
        ],
        "metric": "no review, no end",
        "caption": "every result keeps its evidence",
    },
}
