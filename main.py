#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short text (924 chars + one trailing newline = 925 chars in
the file, under the 1000-char gate) to /output/entry.txt: a day-by-day seven-day desk-break plan for office
workers, one routine per day of five minutes or less, no equipment,
all seated at the desk. Deterministic: same bytes on every run.

Design (see BRIEF.md): every day names the weekday, the time of day,
the exact moves and how long to hold / how many times to repeat them.
Safety first — all moves seated, feet flat, no bouncing or forcing,
stop if anything hurts sharply; no neck rolls, backbends, standing
balance or floor work. Stretches every day, eye rest (Tue + Sun),
posture work (Fri + sit-tall cue), breathing reset closing every day.
"""

import os

ENTRY_TEXT = """Seven-Day Desk-Break Plan \u2014 5 min a day, no equipment, all seated.
Sit tall, feet flat. Move slowly, never bounce or force it. Stop if anything hurts.
MON 10:30 Neck: ear to right shoulder 15s; left 15s; chin to chest 15s; 5 slow shoulder rolls each way.
TUE 10:30 Eyes (20-20-20): look 20 feet away for 20s; blink slowly 10x; cover eyes with warm palms 20s.
WED 14:00 Shoulders: arms out, small circles 10x each way; squeeze shoulder blades together, hold 5s, 5x.
THU 14:00 Back: twist gently right, hold 15s; left, 15s; lift chest, hold 10s; hug one knee to chest 15s each side.
FRI 10:30 Posture: chin tuck, head back gently, hold 5s, 8x; sit tall, belly in, hold 10s, 3x.
SAT 11:00 Hands: prayer stretch 15s; fingers back 15s; spread fingers 5s, make a fist 5s, 5x.
SUN 11:00 Full reset: repeat your favourite move from each day, 30s each, then 5 slow breaths.
End every day: 3 slow breaths, shoulders down, eyes closed."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
