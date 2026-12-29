#!/usr/bin/env python3
import subprocess
import sys
import time

# NOTE: this is some crap i had gemini neon spit out

if len(sys.argv) < 3:
    sys.exit("Usage: scroll.py <width> <command>")

WIDTH = int(sys.argv[1])
CMD = " ".join(sys.argv[2:])
SCROLL_DELAY = 0.5
POLL_INTERVAL = 0.3 
PADDING = "  •  "

def get_output():
    try:
        out = subprocess.check_output(
                CMD, shell=True, text=True, stderr=subprocess.DEVNULL
                )
        lines = out.strip().splitlines()
        return lines[0] if lines else ""
    except subprocess.CalledProcessError:
        return ""

text = ""
last_text = ""
offset = 0
last_poll = 0.0

try:
    while True:
        now = time.monotonic()
        if now - last_poll >= POLL_INTERVAL:
            text = get_output()
            last_poll = now
            if text != last_text:
                last_text = text
                offset = 0

        if not text:
            print("", flush=True)
        elif len(text) <= WIDTH:
            print(text, flush=True)
        else:
            padded = text + PADDING
            doubled = padded + padded
            print(doubled[offset : offset + WIDTH], flush=True)
            offset = (offset + 1) % len(padded)

        time.sleep(SCROLL_DELAY)
except (KeyboardInterrupt, BrokenPipeError):
    pass
