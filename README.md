# Agent Plan Dependency Cycle Visualizer

Finds hidden dependency cycles and blocked tasks in AI agent plans, then emits a Mermaid graph.

## Pain point
Developers are adopting AI agents, MCP tools, automated review, cost controls, and AI media workflows faster than their guardrails. This tool focuses on one small failure mode and makes it visible from the command line.

## Why now
Today's trend research showed sustained interest in open-source AI agents, MCP servers, CLI-native developer tools, cost-aware workflows, code review automation, and AI media production. Agentic coding workflows are trending, but multi-step plans often fail because prerequisites are circular or underspecified.

## Install and run
Requires Python 3.10+. No third-party dependencies.

```bash
python agent_plan_dependency_cycle_visualizer.py examples/plan.json --mermaid
```

## Example
Input: `examples/plan.json`

```bash
python agent_plan_dependency_cycle_visualizer.py examples/plan.json --mermaid
```

Expected output includes:

```text
Cycle detected: design-api -> write-client -> design-api
```

## Self-check
```bash
python agent_plan_dependency_cycle_visualizer.py examples/plan.json --mermaid || true
```
Some checks intentionally return non-zero when risks are found.

## Roadmap
- Add SARIF/JSON export for CI.
- Add more built-in rules from community examples.
- Publish packaged binaries for common platforms.
- Add GitHub Action examples.

## License
MIT
