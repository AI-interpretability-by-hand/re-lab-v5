# V5 · State and memory in Mamba and hybrid models

**Mamba 与混合架构的状态记忆**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#V5) · Python 3.12 · NumPy 2.3.5

给当前输出加 1，和给循环状态加 1，眼前的读数可以完全相同。再读三个 token，哪一次改动还能看见？

Adding one to the current output and adding one to recurrent memory can produce identical readings now. Which edit will still be visible three tokens later?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO change`。先从状态扰动中减去沿单位键投影的 beta 倍，再按 alpha 衰减。 将 `todo("change")` 替换为你的表达式。

Find `# TODO change` in `lab.py`. Subtract beta times the unit-key projection of the perturbation and apply decay alpha. Replace `todo("change")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

在读数为零的时刻，状态还保留了多少扰动？

How much of the perturbation remains when the readout vanishes?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
