# Umbra XIV 性能优化版

> 这是 [Umbra XIV](https://github.com/una-xiv/umbra)（国服维护版 [QianChangUwU/umbra](https://github.com/QianChangUwU/umbra)）的**性能优化分支**，不是原版。
>
> ⚠ 为了性能做了一些取舍，**部分动画效果和界面美观度可能缺失或与原版不同**。

![下载量](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fextrant%2Fumbra-perf%2Fmain%2Frepo.json&query=%24%5B0%5D.DownloadCount&label=%E4%B8%8B%E8%BD%BD%E9%87%8F&style=for-the-badge&cacheSeconds=3600)
![版本](https://img.shields.io/github/v/release/extrant/umbra-perf?label=%E7%89%88%E6%9C%AC&style=for-the-badge)

## 安装

1. 在 Dalamud 设置 → 测试版 → 自定义插件仓库中添加：

   ```
   https://raw.githubusercontent.com/extrant/umbra-perf/main/repo.json
   ```

2. **先卸载原版 Umbra**，再在插件安装器中搜索“Umbra XIV 性能优化版”安装。两者内部名相同、共用同一份配置，不能同时安装；你原来的工具栏布局和设置会保留。

## 优化了什么

- 合并 Una.Drawing 上游的样式缓存：样式没变时不再每帧重算。
- 交互窗口按需创建：鼠标离组件较远、组件也没有处于交互状态时，不再每帧为它开一个 ImGui 窗口。
- 每次渲染只读一次系统时间；遍历子节点时用对象池代替 `ToArray()`，减少每帧的内存分配。

## 实测效果

海都、90 帧上限、人物静止，新旧版本交替各测 60 秒：

| 指标 | 优化前 | 优化后 | 变化 |
|---|---|---|---|
| 插件总 CPU | 156.5 ms/s | 55.2 ms/s | −65% |
| 插件内存分配 | 61.8 MB/s | 7.9 MB/s | −87% |
| 整个游戏的 0 代垃圾回收 | 121 次/分 | 53 次/分 | −56% |
| ImGui 窗口 | 46 个 | 18 个 | 与不装 Umbra 时相同 |
| 插件统计窗口里的绘制耗时 | 0.238 ms | 0.206 ms | 约 −13% |

## 作者

原作者 Una；国服适配 QiongHHHZZZ、QianChangUwU；性能优化 Siren。

本项目沿用原项目的 AGPL-3.0 许可证。

---

![](https://una-xiv.github.io/umbra-docs/images/readme-header.png)

Transform your Final Fantasy XIV gameplay experience with a fully customizable toolbar that unifies all your
essential HUD elements into a single uniform interface. Effortlessly track quest objectives, gathering
nodes, FATEs, and more with 3D world markers. Designed for complete modularity, Umbra lets you tailor every
aspect of your toolbar and markers to match your unique playstyle, ensuring a seamless integration with your
existing UI. Dive into a new level of convenience and customization with Umbra!

![](https://una-xiv.github.io/umbra-docs/images/toolbar.png)

---
<div align=center>

[![](https://img.shields.io/badge/umbra-website-gold?style=for-the-badge)](https://una-xiv.github.io/umbra-docs)
[![](https://img.shields.io/discord/1263935915517149298?style=for-the-badge)](https://discord.gg/xaEnsuAhmm)
![](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fkamori.goats.dev%2FPlugin%2FDownloadCounts&query=Umbra&style=for-the-badge&label=Downloads&cacheSeconds=3600)
![](https://img.shields.io/github/v/tag/una-xiv/umbra?logo=github&style=for-the-badge)

</div>
