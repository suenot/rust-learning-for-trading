#!/usr/bin/env python3
"""Render README.md (EN) and README.ru.md (RU) from the templates in this folder.

Single source of truth: curriculum.tsv (365 titles), months.tsv (12 months), the
chapters/ folder (which days exist) and the two README.*.tmpl.md templates.
Usage: python3 scripts/readme/gen_readme.py [--check]
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CH = ROOT / "chapters"

def tsv(name):
    return [l.split("\t") for l in (HERE / name).read_text(encoding="utf-8").splitlines() if l.strip()]

def chapter_dirs():
    found = {}
    for d in sorted(CH.iterdir()):
        m = re.search(r"(\d{3})", d.name)
        if d.is_dir() and m and (d / "en.md").exists() and (d / "ru.md").exists():
            found[int(m.group(1))] = d.name
    return found

def ranges(nums):
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if i == j else f"{nums[i]}\u2013{nums[j]}")
        i = j + 1
    return ", ".join(out)

L = {
    "en": dict(
        file="README.md", md="en.md", title=1, day="Day", month="Month", days="Days", theme="Theme",
        build="You build", planned="planned",
        status="{w} of 365 chapters are written; {m} are still to do: days {r}.\n\n"
               "Gaps hurt most in Month 1 and Month 2 (control flow, constants, input, the start of ownership), "
               "because that is where a beginner starts. Missing chapters are tracked in "
               "[#599](https://github.com/suenot/rust-learning-for-trading/issues/599); the titles in the tables below are the plan.",
        summary="{t} \u00b7 {a}\u2013{b} \u00b7 {w}/{n} written", mlabel="Month {n} \u00b7 {name}",
    ),
    "ru": dict(
        file="README.ru.md", md="ru.md", title=2, day="День", month="Месяц", days="Дни", theme="Тема",
        build="Что строим", planned="в плане",
        status="Написано {w} глав из 365, осталось {m}: дни {r}.\n\n"
               "Больнее всего пробелы в месяцах 1 и 2 (ветвления, константы, ввод данных, начало владения): "
               "с них начинает новичок. Недостающие главы собраны в "
               "[#599](https://github.com/suenot/rust-learning-for-trading/issues/599); названия в таблицах ниже это план.",
        summary="{t} \u00b7 дни {a}\u2013{b} \u00b7 написано {w}/{n}", mlabel="Месяц {n} \u00b7 {name}",
    ),
}

def render(lang):
    c = L[lang]
    cur = {int(r[0]): r for r in tsv("curriculum.tsv")}
    months = tsv("months.tsv")
    have = chapter_dirs()
    missing = [d for d in range(1, 366) if d not in have]
    written = 365 - len(missing)
    ti = c["title"]
    idx = 3 if lang == "ru" else 4          # month name column
    bi = 5 if lang == "ru" else 6           # month build column
    bl = 7 if lang == "ru" else 8           # month blurb column

    def link(day, text):
        return f"[{text}](chapters/{have[day]}/{c['md']})" if day in have else None

    path = [f"| {c['month']} | {c['days']} | {c['theme']} | {c['build']} |", "|---|---|---|---|"]
    chapters = []
    for m in months:
        n, a, b = int(m[0]), int(m[1]), int(m[2])
        cap = link(b, m[bi]) or f"{m[bi]} ({c['planned']})"
        path.append(f"| {n} | {a}\u2013{b} | **{m[idx]}.** {m[bl]} | {cap} |")
        w = sum(1 for d in range(a, b + 1) if d in have)
        total = b - a + 1
        head = c["summary"].format(t=c["mlabel"].format(n=n, name=m[idx]), a=a, b=b, w=w, n=total)
        rows = [f"| {c['day']} | {c['theme']} |", "|---|---|"]
        for d in range(a, b + 1):
            t = cur[d][1 if lang == "ru" else 2]
            rows.append(f"| {d:03d} | {link(d, t) or t + ' *(' + c['planned'] + ')*'} |")
        chapters.append(f"<details>\n<summary>{head}</summary>\n\n" + "\n".join(rows) + "\n\n</details>\n")

    status = c["status"].format(w=written, m=len(missing), r=ranges(missing))
    tmpl = (HERE / f"README.{lang}.tmpl.md").read_text(encoding="utf-8")
    return c["file"], (tmpl.replace("{{written}}", str(written)).replace("{{path}}", "\n".join(path))
                       .replace("{{status}}", status).replace("{{chapters}}", "\n".join(chapters)))

def main():
    check = "--check" in sys.argv
    bad = False
    for lang in ("en", "ru"):
        name, text = render(lang)
        target = ROOT / name
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                print(f"stale: {name}"); bad = True
        else:
            target.write_text(text, encoding="utf-8"); print(f"wrote {name}")
    sys.exit(1 if bad else 0)

main()
