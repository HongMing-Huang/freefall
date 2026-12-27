"""Keep the menu-bar command box translations in sync with its Swift source."""

import re
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app" / "Sources" / "FreefallApp"
KEY = re.compile(r'(?<![A-Za-z])L\("([^"\n]+)"\)')
ENTRY = re.compile(r'^"((?:[^"\\]|\\.)*)" = "((?:[^"\\]|\\.)*)";$', re.MULTILINE)
FORMAT = re.compile(r"%(?:\d+\$)?(?:\.\d+)?[d@f]")


def strings(language):
    contents = (APP / "Resources" / f"{language}.lproj" / "Localizable.strings").read_text()
    entries = ENTRY.findall(contents)
    assert len(entries) == len(contents.splitlines()), f"Invalid {language} .strings syntax"
    result = dict(entries)
    assert len(result) == len(entries), f"Duplicate {language} keys"
    return result


def test_command_box_localizations_cover_keys_and_placeholders():
    english, chinese = strings("en"), strings("zh-Hans")
    assert english.keys() == chinese.keys()
    sources = ("PopoverView.swift", "Components.swift", "CommandBoxFocus.swift")
    used = set().union(*(KEY.findall((APP / file).read_text()) for file in sources))
    assert used <= english.keys()
    for key in english:
        assert sorted(FORMAT.findall(english[key])) == sorted(FORMAT.findall(chinese[key])), key
        assert chinese[key].strip(), key
