# Agent Plan Dependency Cycle Visualizer

Finds hidden dependency cycles and blocked tasks in AI agent plans, then emits a Mermaid graph.

## 解决的痛点
AI agent、MCP、自动化代码审查、成本控制和 AI 多媒体工作流正在快速普及，但很多小风险在合并、发布或生成内容前很难被看见。本工具用一个可运行 CLI 解决一个明确痛点。

## 为什么现在值得做
当天趋势调研显示：开源 AI agent、MCP 服务、CLI 开发者工具、成本治理、代码审查自动化、AI 视频/内容生产仍是热点。Agentic coding workflows are trending, but multi-step plans often fail because prerequisites are circular or underspecified.

## 安装/运行
需要 Python 3.10+，无第三方依赖。

```bash
python agent_plan_dependency_cycle_visualizer.py examples/plan.json --mermaid
```

## 示例
输入文件：`examples/plan.json`

```bash
python agent_plan_dependency_cycle_visualizer.py examples/plan.json --mermaid
```

输出包含：

```text
Cycle detected: design-api -> write-client -> design-api
```

## 自检
```bash
python agent_plan_dependency_cycle_visualizer.py examples/plan.json --mermaid || true
```
部分工具发现风险时会故意返回非 0。

## 路线图
- 增加 SARIF/JSON 输出，便于 CI 集成。
- 根据社区案例扩展规则。
- 发布跨平台可执行文件。
- 增加 GitHub Action 示例。

## 许可证
MIT
