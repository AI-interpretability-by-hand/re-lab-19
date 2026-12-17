# 19 · Reading an edge in an attribution graph

**归因图中一条边的含义**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#19) · Python 3.12 · Standard library · 标准库

一条边的权重等于 1。把源节点的激活置零，目标词的 logit 会下降多少？还得看这条边通向阈值的哪一侧。

An edge has weight one. How far will the target logit fall if we set the source activation to zero? The answer depends on which side of a threshold we land on.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO logit`。对激活前值 z 使用严格大于 0.5 的跳跃式门，开启后把 z 的两倍写入 logit。 将 `todo("logit")` 替换为你的表达式。

Find `# TODO logit` in `lab.py`. Open the gate only when z strictly exceeds 0.5. Write twice z when open and zero otherwise. Replace `todo("logit")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

把源激活设成 1.4，先手算边界，再检查浮点误差。

Set the source to 1.4. Compare the exact boundary with floating point.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
