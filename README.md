# pairwise-overwatch-turn

## 领域

游戏、图形与多媒体

## 主题

战术回合的警戒射击与行动点结算

## 说明

警戒连续扫掠、掩体状态版本、行动点原子结算。

初始状态下 `game/tactics.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
