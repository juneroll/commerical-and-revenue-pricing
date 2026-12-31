"""Check your work.

  python check.py             show your progress on everything
  python check.py sql 4       check SQL exercise 4
  python check.py sql         check every SQL exercise you have started
  python check.py python      check exercises/python/pricing.py
  python check.py excel       check exercises/excel/my_answers.json
  python check.py exam1       mark exam 1     (add --explain to see why)
  python check.py exam2       mark exam 2     (add --explain to see why)
  python check.py exam3       mark the Excel screen in exam 3
"""
from __future__ import annotations

import importlib.util
import json
import math
import sys
import warnings
from pathlib import Path

import pandas as pd

from run import connect, query

ROOT = Path(__file__).parent
PASS_MARK = 80  # percent


# ------------------------------------------------------------------ helpers
def close(a, b, rel=5e-4, abs_=0.011) -> bool:
    """Equal as text, or as numbers within a small tolerance."""
    if a is None or b is None or (isinstance(a, float) and math.isnan(a)):
        return a is b or (isinstance(b, float) and math.isnan(b))
    try:
        return math.isclose(float(a), float(b), rel_tol=rel, abs_tol=abs_)
    except (TypeError, ValueError):
        return str(a).strip().lower() == str(b).strip().lower()


def body(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    return "\n".join(x for x in lines if x.strip() and not x.strip().startswith("--"))


def key(value):
    """Sort key that ignores rounding, so row order does not matter."""
    try:
        return (0, float(f"{float(value):.4g}"), "")
    except (TypeError, ValueError):
        return (1, 0.0, str(value))


# --------------------------------------------------------------------- SQL
def compare(mine: pd.DataFrame, answer: pd.DataFrame, ordered: bool) -> str | None:
    """Return a hint if the results differ, or None if they match."""
    if mine.shape[1] != answer.shape[1]:
        return (f"Your query returns {mine.shape[1]} columns; the question asks for "
                f"{answer.shape[1]}: {', '.join(answer.columns)}.")
    if len(mine) != len(answer):
        more = "more" if len(mine) > len(answer) else "fewer"
        return f"You have {len(mine):,} rows, which is {more} than expected. Look at your filter or your grouping."
    a, b = mine.values.tolist(), answer.values.tolist()
    if not ordered:
        a, b = (sorted(rows, key=lambda r: [key(x) for x in r]) for rows in (a, b))
    for i, (ra, rb) in enumerate(zip(a, b), 1):
        for name, x, y in zip(answer.columns, ra, rb):
            if not close(x, y):
                if ordered and sorted(map(str, mine.iloc[:, 0])) == sorted(map(str, answer.iloc[:, 0])) \
                        and name == answer.columns[0]:
                    return f"Right rows, wrong order. The first mismatch is at row {i}."
                shown = f"{x:,.4g}" if isinstance(x, float) else x
                return f"Column '{name}' does not match the answer. One of your values is {shown}."
    return None


def check_sql(which: int | None = None) -> list[tuple[str, str, str]]:
    con, out = connect(), []
    for path in sorted((ROOT / "exercises" / "sql").glob("*.sql")):
        n = int(path.name[:2])
        if which and n != which:
            continue
        label = f"SQL {n:02d}"
        if not body(path):
            out.append((label, "todo", "not started"))
            continue
        solution = ROOT / "solutions" / "sql" / path.name
        try:
            mine = query(con, path.read_text(encoding="utf-8"))
        except Exception as err:
            out.append((label, "wrong", f"The query does not run: {err}"))
            continue
        text = solution.read_text(encoding="utf-8")
        hint = compare(mine, query(con, text), "-- order: yes" in text)
        out.append((label, "wrong" if hint else "right", hint or path.stem[3:].replace("_", " ")))
    return out


# ------------------------------------------------------------------ Python
def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_python() -> list[tuple[str, str, str]]:
    try:
        mine = load(ROOT / "exercises" / "python" / "pricing.py")
    except Exception as err:
        return [("Python", "wrong", f"pricing.py does not load: {err}")]
    ref = load(ROOT / "solutions" / "python" / "pricing.py")
    con = connect()
    juice = {p: query(con, f"SELECT * FROM juice_sales WHERE product_id={p}") for p in (5, 11)}
    cases = {
        "contribution_margin_pct": [(10, 6), (4.0, 2.6), (1.96, 1.58)],
        "break_even_volume_change": [(40, -10), (30, 5), (19.3, -5)],
        "midpoint_elasticity": [(2, 100, 3, 60), (3, 60, 2, 100)],
        "best_price": [(6, -3), (1.58, -2.43)],
        "pocket_price": [(100, [10, 5], [3, 2.5]), (640, [12], [])],
        "loglog_elasticity": [(juice[5],), (juice[11],)],
        "controlled_elasticity": [(juice[5],), (juice[11],)],
        "rooms_to_protect": [(50, 15, 100, 200), (40, 12, 95, 130)],
    }
    out = []
    for name, runs in cases.items():
        state, note = "right", ""
        for args in runs:
            try:
                got = getattr(mine, name)(*args)
            except NotImplementedError:
                state, note = "todo", "not started"
                break
            except Exception as err:
                state, note = "wrong", f"it stops with an error: {err}"
                break
            if got is None or not close(got, getattr(ref, name)(*args), rel=1e-3, abs_=1e-3):
                shown = "that data" if isinstance(args[0], pd.DataFrame) else args
                state, note = "wrong", f"for {shown} you return {got}, which is not right yet"
                break
        if name == "best_price" and state == "right":
            try:
                mine.best_price(6, -0.8)
                state, note = "wrong", "it should raise ValueError when elasticity is -0.8"
            except ValueError:
                pass
        out.append((name, state, note))
    return out


# -------------------------------------------------------------- JSON answers
FILES = {
    "excel": ("exercises/excel/my_answers.json", "solutions/excel_key.json"),
    "exam1": ("exams/answers/exam1.json", "solutions/exams/exam1_key.json"),
    "exam2": ("exams/answers/exam2.json", "solutions/exams/exam2_key.json"),
    "exam3": ("exams/answers/exam3_screen.json", "solutions/exams/exam3_screen_key.json"),
}


def check_json(kind: str):
    mine_path, key_path = (ROOT / p for p in FILES[kind])
    try:
        mine = json.loads(mine_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        sys.exit(f"{mine_path.name} is not valid JSON (line {err.lineno}). "
                 'Text answers need "quotes"; every line but the last needs a comma.')
    answers, out = json.loads(key_path.read_text(encoding="utf-8")), []
    for q, k in answers.items():
        given = mine.get(q)
        if given is None or given == "":
            state = "todo"
        elif isinstance(k["answer"], str):
            state = "right" if str(given).strip().upper() == k["answer"].upper() else "wrong"
        else:
            try:
                state = "right" if abs(float(given) - k["answer"]) <= k["within"] else "wrong"
            except (TypeError, ValueError):
                state = "wrong"
        out.append((q, state, k))
    return out


def nice(x) -> str:
    return x if isinstance(x, str) else f"{round(x, 2):,.10g}"


def mark(kind: str, explain: bool) -> None:
    rows = check_json(kind)
    if all(state == "todo" for _, state, _ in rows):
        print(f"No answers yet. Fill in {FILES[kind][0]}, save it, and run this again.")
        return
    right = sum(state == "right" for _, state, _ in rows)
    score = 100 * right / len(rows)
    for q, state, k in rows:
        if state != "right":
            line = f"  {q}: {'blank' if state == 'todo' else 'not right'}. Reread {k['reread']}."
            print(line + (f"\n      Answer {nice(k['answer'])}. {k['why']}" if explain else ""))
    print(f"\nScore: {right} of {len(rows)} ({score:.0f}%).", end=" ")
    if score >= PASS_MARK:
        print("Pass. Move on, and come back in two weeks to check it stuck.")
    else:
        print(f"The pass mark is {PASS_MARK}%. Reread the parts above, wait two days, and take it again.")


# ------------------------------------------------------------------ report
SIGN = {"right": "[x]", "wrong": "[!]", "todo": "[ ]"}


def show(rows) -> bool:
    for label, state, note in rows:
        print(f"  {SIGN[state]} {label:<26}{note}")
    return any(state == "wrong" for _, state, _ in rows)


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    explain = "--explain" in sys.argv
    warnings.simplefilter("ignore")
    what = args[0] if args else "all"
    if what == "sql":
        sys.exit(show(check_sql(int(args[1]) if len(args) > 1 else None)))
    if what == "python":
        sys.exit(show(check_python()))
    if what in FILES:
        mark(what, explain)
        return
    if what != "all":
        sys.exit(__doc__)
    bad = False
    print("SQL exercises")
    bad |= show(check_sql())
    print("\nPython exercises")
    bad |= show(check_python())
    print("\nExcel and exams")
    for kind in FILES:
        rows = check_json(kind)
        right = sum(s == "right" for _, s, _ in rows)
        started = any(s != "todo" for _, s, _ in rows)
        print(f"  {'   ' if started else '[ ]'} {kind:<26}{f'{right} of {len(rows)} right' if started else 'not started'}")
    print("\n[x] right   [!] needs another look   [ ] not started")
    sys.exit(bad)


if __name__ == "__main__":
    main()
