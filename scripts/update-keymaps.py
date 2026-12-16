#!/usr/bin/env python3
"""Render the two checked-in keyboard mappings in README.md."""

import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LAYERS = ("Mac", "Windows", "Numbers", "Symbols", "Function", "Gaming", "Workspace", "Move window")
LAYER_KEYS = ("MacOS", "Windows", "numbers", "symbols", "function", "gaming_layer", "MoveToWorkspace", "MoveWindowToWS")
LAYER_LABELS = ("Mac", "Win", "Num", "Sym", "Fn", "Game", "Work", "Move")
ROW_SIZES = (12, 12, 12, 6)
YU_ROWS = [
    [(row, col) for col in (*range(6), *range(7, 12))] + [(3, 9 + row)]
    for row in range(3)
] + [[(3, col) for col in range(3, 9)]]
YU_EXTRAS = ((3, 0), (3, 1), (0, 6), (1, 6))
START = "<!-- BEGIN GENERATED KEYMAPS -->"
END = "<!-- END GENERATED KEYMAPS -->"
KEYS = {
    "ESCAPE": "Esc", "BACKSPACE": "Bksp", "BSPACE": "Bksp", "CAPSLOCK": "Caps", "SCOLON": ";", "SEMICOLON": ";",
    "COMMA": ",", "DOT": ".", "PERIOD": ".", "SLASH": "/", "FSLH": "/", "BSLASH": "\\", "BACKSLASH": "\\",
    "EXLM": "!", "EXCL": "!", "AT": "@", "HASH": "#", "DLR": "$", "DLLR": "$", "PERC": "%", "PRCNT": "%",
    "CIRC": "^", "CARET": "^", "AMPR": "&", "AMPERSAND": "&", "ASTR": "*", "ASTRK": "*",
    "LPRN": "(", "RPRN": ")", "LEFT_PARENTHESIS": "(", "RIGHT_PARENTHESIS": ")",
    "LBRACKET": "[", "RBRACKET": "]", "LEFT_BRACKET": "[", "RIGHT_BRACKET": "]",
    "LCBR": "{", "RCBR": "}", "LEFT_BRACE": "{", "RIGHT_BRACE": "}", "QUOTE": "'", "SINGLE_QUOTE": "'",
    "DQUO": '"', "DOUBLE_QUOTES": '"', "QUES": "?", "QUESTION": "?", "PIPE": "|",
    "UNDS": "_", "UNDERSCORE": "_", "EQUAL": "=", "GRAVE": "`", "TILD": "~", "TILDE": "~",
    "MINUS": "-", "PLUS": "+", "LT": "<", "LESS_THAN": "<", "GT": ">", "GREATER_THAN": ">",
    "LEFT_SHIFT": "Shift", "LSHIFT": "Shift", "LSFT": "Shift", "LEFT_ALT": "Alt", "LALT": "Alt",
    "LEFT_CONTROL": "Ctrl", "LCTRL": "Ctrl", "LCTL": "Ctrl", "LEFT_GUI": "GUI", "LEFT_WIN": "GUI", "LGUI": "GUI",
    "HOME": "Home", "END": "End", "PGUP": "PgUp", "PAGE_UP": "PgUp", "PGDOWN": "PgDn", "PAGE_DOWN": "PgDn",
    "INSERT": "Ins", "INS": "Ins", "PSCREEN": "PrtSc", "PRINTSCREEN": "PrtSc", "DELETE": "Del",
    "C_PP": "Play", "MPLY": "Play", "C_BRI_UP": "Bri+", "BRIU": "Bri+", "C_BRI_DN": "Bri-", "BRID": "Bri-",
    "C_VOL_DN": "Vol-", "VOLD": "Vol-", "C_MUTE": "Mute", "MUTE": "Mute", "C_VOL_UP": "Vol+", "VOLU": "Vol+",
    "C_RESET": "Reset", "OUT_USB": "USB", "OUT_BLE": "BLE",
    "LA": "Alt", "LC": "Ctrl", "LS": "Shift", "LG": "GUI", "LCG": "Ctrl+GUI",
}
ZMK_HOLDS = {"q_escape", "home_row"}
ZMK_LAYER_HOLDS = {"numbers_tap", "symbols_tap", "workspace_tap"}


def key_name(code):
    code = code.removeprefix("KC_")
    if match := re.fullmatch(r"(\w+)\((.+)\)", code):
        modifier, key = match.groups()
        return f"{key_name(modifier)}+{key_name(key)}"
    if match := re.fullmatch(r"(?:NUMBER_|N)([0-9])", code):
        return match[1]
    return KEYS.get(code, code.title() if len(code) > 1 and not code.startswith("F") else code)


def zmk_action(binding):
    behavior, *args = binding[1:].split()
    if behavior == "kp":
        return key_name(args[0])
    if behavior in ZMK_HOLDS:
        return f"{key_name(args[1])}/{key_name(args[0])}"
    if behavior in ZMK_LAYER_HOLDS:
        return f"{key_name(args[1])}/{LAYER_LABELS[int(args[0])]}"
    if behavior in ("mo", "tog", "to"):
        label = LAYER_LABELS[int(args[0])]
        return label if behavior == "mo" else f"{behavior}:{label}"
    if behavior in ("trans", "none", "bootloader"):
        return {"trans": "...", "none": "--", "bootloader": "Boot"}[behavior]
    if behavior == "bt":
        if args[0] == "BT_SEL":
            return f"BT {args[1]}"
        return {"BT_CLR": "Unpair", "BT_CLR_ALL": "Unpair all"}.get(args[0], " ".join(args))
    if behavior == "out":
        return key_name(args[0])
    return " ".join((behavior, *args))


def vial_macro_tap(code, profile):
    if match := re.fullmatch(r"M(\d+)", str(code)):
        macro = profile["macro"][int(match[1])]
        if len(macro) == 3:
            down, delay, up = macro
            if down[0] == "down" and delay[0] == "delay" and up == ["up", down[1]]:
                return down[1], delay[1]


def vial_action(code, profile):
    if code in (-1, "KC_NO", "KC_TRNS"):
        return "..." if code == "KC_TRNS" else "--"
    if match := re.fullmatch(r"(TD|MO|TG|TO)\((\d+)\)", code):
        behavior, number = match[1], int(match[2])
        if behavior == "TD":
            tap, hold, *_ = profile["tap_dance"][number]
            return f"{vial_action(tap, profile)}/{vial_action(hold, profile)}"
        layer = LAYER_LABELS[number]
        return layer if behavior == "MO" else f"{'tog' if behavior == 'TG' else 'to'}:{layer}"
    if tap := vial_macro_tap(code, profile):
        return key_name(tap[0])
    return key_name(code)


def unpack_rows(bindings):
    if len(bindings) != sum(ROW_SIZES):
        raise ValueError(f"Zen layer has {len(bindings)} positions, expected {sum(ROW_SIZES)}")
    rows = []
    for size in ROW_SIZES:
        rows.append(bindings[:size])
        bindings = bindings[size:]
    return rows


def ascii_map(rows):
    widths = [max(len(row[index]) for row in rows[:3]) for index in range(12)]
    for index, key in enumerate(rows[3], start=3):
        widths[index] = max(widths[index], len(key))
    output = []
    for row in rows:
        half = len(row) // 2
        left_start = 6 - half
        left = " ".join(f"[{key:^{widths[index]}}]" for index, key in enumerate(row[:half], left_start))
        right = " ".join(f"[{key:^{widths[index]}}]" for index, key in enumerate(row[half:], 6))
        output.append(" " * sum(width + 3 for width in widths[:left_start]) + left + "    " + right)
    return "\n".join(output)


def timing_summary(source, profile):
    def term(name):
        return int(re.search(rf"{name}:.*?tapping-term-ms = <(\d+)>;", source, re.S)[1])

    def dance(code):
        match = re.fullmatch(r"TD\((\d+)\)", str(code))
        return profile["tap_dance"][int(match[1])] if match else None

    def pulse(code):
        tap = vial_macro_tap(code, profile)
        return tap[1] if tap else None

    def milliseconds(values):
        values = sorted({value for value in values if value is not None})
        return ", ".join(f"{value} ms" for value in values) or "—"

    rows = profile["layout"][0]
    left, right = (dance(rows[3][col]) for col in (5, 6))
    home = [
        action
        for row, col in YU_ROWS[1]
        if (action := dance(rows[row][col])) and not str(action[1]).startswith("MO(")
    ]
    home_terms = milliseconds(action[-1] for action in home)
    left_term = milliseconds([left and left[-1]])
    right_term = milliseconds([right and right[-1]])
    home_pulses = milliseconds(pulse(action[0]) for action in home)
    enter_pulse = pulse(right[0]) if right else None
    enter_macro = f" and {enter_pulse} ms for the Enter macro" if enter_pulse is not None else ""
    return [
        "| Keyboard | Home-row hold | Tab/Numbers hold | Enter/Symbols hold |",
        "| --- | ---: | ---: | ---: |",
        f"| Corne-ish Zen v2 | {term('home_row')} ms | {term('numbers_tap')} ms | {term('symbols_tap')} ms |",
        f"| YU-WC46 | {home_terms} | {left_term} | {right_term} |",
        "",
        f"The YU receiver uses {home_pulses} for home-row tap macros{enter_macro}. "
        f"Its global tap-code delay is {profile['settings']['18']} ms. "
        "The Zen uses native ZMK hold-tap.",
    ]


def render():
    source = (ROOT / "config/corneish_zen.keymap").read_text()
    profile = json.loads((ROOT / "vial/yu-wc46.vil").read_text())
    layout = profile["layout"]
    if len(layout) != len(LAYERS):
        raise ValueError(f"Expected {len(LAYERS)} Vial layers, got {len(layout)}")
    yu_has_bindings = [any(code not in (-1, "KC_TRNS") for row in layer for code in row) for layer in layout]
    fingerprint = hashlib.sha256((source + "\n" + json.dumps(profile, sort_keys=True)).encode()).hexdigest()
    output = [
        START, f"<!-- Keymap sources SHA-256 {fingerprint} -->", "",
        "| Layer | Corne-ish Zen v2 | YU-WC46 |",
        "| --- | --- | --- |",
        *(f"| {name} | Yes | {'Yes' if available else '—'} |" for name, available in zip(LAYERS, yu_has_bindings)),
        "", *timing_summary(source, profile), "",
    ]
    for layer, node, name, available in zip(layout, LAYER_KEYS, LAYERS, yu_has_bindings):
        bindings = re.search(rf"^        {node} \{{.*?\bbindings = <([^>]+)>;", source, re.M | re.S)
        if bindings is None:
            raise ValueError(f"Missing Zen layer {node}")
        zen = unpack_rows([zmk_action(binding.strip()) for binding in re.findall(r"&[^&]+", bindings[1])])
        yu = [[vial_action(layer[row][col], profile) for row, col in positions] for positions in YU_ROWS]
        output.extend((f"<details><summary>{name}</summary>", ""))
        maps = (("Corne-ish Zen v2", zen),)
        if available:
            maps = (("Both keyboards", zen),) if zen == yu else (*maps, ("YU-WC46", yu))
        for label, rows in maps:
            output.extend((label, "", "```text", ascii_map(rows), "```", ""))
        if available:
            extras = [vial_action(layer[row][col], profile) for row, col in YU_EXTRAS]
            output.extend((f"YU extra buttons (left upper/lower, right upper/lower) `[{extras[0]}] [{extras[1]}]    [{extras[2]}] [{extras[3]}]`", ""))
        output.extend(("</details>", ""))
    return "\n".join((*output, END))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the README layout is stale")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    old = readme.read_text()
    prefix, separator, tail = old.partition(START)
    _, end, suffix = tail.partition(END)
    if not separator or not end:
        parser.error("README keymap markers are missing")
    new = prefix + render() + suffix
    if old != new:
        if args.check:
            parser.error("README keymaps are stale. Run python3 scripts/update-keymaps.py")
        readme.write_text(new)


if __name__ == "__main__":
    main()
