#!/usr/bin/env python
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

_SAFE_NODE_RE = re.compile(r"[^0-9A-Za-z_]")


def load(path: str) -> list[dict[str, Any]]:
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    tasks = data.get("tasks", data) if isinstance(data, dict) else data
    if not isinstance(tasks, list):
        raise ValueError("plan must be a JSON array or an object with a tasks array")
    return tasks


def analyze(tasks: list[dict[str, Any]]):
    names = {t["id"] for t in tasks}
    deps = {t["id"]: set(t.get("depends_on", [])) for t in tasks}
    missing = sorted((n, d) for n, ds in deps.items() for d in ds if d not in names)
    indeg = {n: 0 for n in names}
    graph = defaultdict(list)
    for n, ds in deps.items():
        for d in ds:
            if d in names:
                graph[d].append(n)
                indeg[n] += 1
    q = deque([n for n, v in indeg.items() if v == 0])
    order = []
    while q:
        n = q.popleft()
        order.append(n)
        for m in graph[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                q.append(m)
    stuck = {n for n, v in indeg.items() if v > 0}
    cyclic = []
    visiting = set()
    visited = set()
    stack = []

    def dfs(n):
        nonlocal cyclic
        visiting.add(n)
        stack.append(n)
        for d in deps.get(n, set()):
            if d not in stuck:
                continue
            if d in visiting:
                i = stack.index(d)
                cyclic = stack[i:] + [d]
                return True
            if d not in visited and dfs(d):
                return True
        visiting.remove(n)
        visited.add(n)
        stack.pop()
        return False

    for n in sorted(stuck):
        if n not in visited and dfs(n):
            break
    return order, cyclic, missing, deps


def _node_id(task_id: str) -> str:
    """Return a Mermaid-safe node id while keeping the label human readable."""
    safe = _SAFE_NODE_RE.sub("_", str(task_id)).strip("_")
    return f"task_{safe or 'empty'}"


def mermaid(deps: dict[str, set[str]]) -> str:
    """Render dependencies as valid Mermaid for ids containing hyphens/spaces."""
    lines = ["flowchart TD"]
    for n, ds in deps.items():
        node = _node_id(n)
        lines.append(f'  {node}["{n}"]')
        for d in sorted(ds):
            dep_node = _node_id(d)
            if d not in deps:
                lines.append(f'  {dep_node}["{d} (missing)"]')
            lines.append(f"  {dep_node} --> {node}")
    return "\n".join(lines)


def write_mermaid(path: str, deps: dict[str, set[str]]) -> None:
    Path(path).write_text(mermaid(deps) + "\n", encoding="utf-8")


def main(argv=None):
    p = argparse.ArgumentParser(description="Detect dependency cycles in AI agent plans")
    p.add_argument("plan")
    p.add_argument("--mermaid", action="store_true", help="Print a Mermaid flowchart")
    p.add_argument("--write-mermaid", metavar="PATH", help="Write the Mermaid flowchart to a file")
    a = p.parse_args(argv)
    tasks = load(a.plan)
    order, cyclic, missing, deps = analyze(tasks)
    if missing:
        print("Missing dependencies: " + ", ".join(f"{n}->{d}" for n, d in missing))
    if cyclic:
        print("Cycle detected: " + " -> ".join(cyclic))
    else:
        print("No cycles. Execution order: " + ", ".join(order))
    if a.mermaid:
        print("\n" + mermaid(deps))
    if a.write_mermaid:
        write_mermaid(a.write_mermaid, deps)
        print(f"Wrote Mermaid graph to {a.write_mermaid}")
    return 2 if cyclic or missing else 0


if __name__ == "__main__":
    sys.exit(main())
