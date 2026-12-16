> [!IMPORTANT]
> **本仓库已停用，性能优化版改为在 fork 库 [extrant/umbra](https://github.com/extrant/umbra) 发布。** 插件仓库地址不变，已安装的会自动从新仓库更新。
>
> **This repository is retired. The performance edition now lives in the fork [extrant/umbra](https://github.com/extrant/umbra).** The plugin repository URL is unchanged, and existing installs update from the new repository automatically.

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

---

# Umbra XIV 性能优化版 · Performance Edition

> 本仓库是 Umbra XIV 的**非官方性能优化分支**，基于国服维护版 [QianChangUwU/umbra](https://github.com/QianChangUwU/umbra)。全部功能归功于原作者 **Una** 及国服维护者 **QiongHHHZZZ**、**QianChangUwU**。
>
> This is an **unofficial performance fork** of Umbra XIV, based on the CN-client edition [QianChangUwU/umbra](https://github.com/QianChangUwU/umbra). All features are the work of the original author **Una** and the CN maintainers **QiongHHHZZZ** and **QianChangUwU**.

> [!WARNING]
> 为了性能做了一些取舍，**部分动画效果和界面美观度可能缺失或与原版不同**。
>
> Some trade-offs were made for performance: **some animations and visual polish may be missing or differ from the original.**

![下载量 Downloads](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fextrant%2FDalamudPlugins%2Fmain%2Fpluginmaster.json&query=%24%5B4%5D.DownloadCount&label=Downloads&style=for-the-badge&cacheSeconds=3600)
![版本 Version](https://img.shields.io/github/v/release/extrant/umbra-perf?label=Version&style=for-the-badge)

## 安装 · Installation

添加自定义插件仓库（Dalamud 设置 → 测试版）· Add this custom repository (Dalamud Settings → Experimental):

```
https://raw.githubusercontent.com/extrant/DalamudPlugins/main/pluginmaster.json
```

**先卸载原版 Umbra 再安装。** 两者共用同一份配置，你的工具栏布局和设置会保留。

**Uninstall the original Umbra first.** Both share the same configuration, so your toolbar layout and settings are kept.

## 性能对比 · Performance

测试条件：海都，锁 90 帧，人物静止，原版与优化版交替各测 3 轮、每轮 60 秒。<br>
Test setup: Limsa Lominsa, 90 FPS cap, character idle, original and optimized builds alternated, 3 runs × 60 s each.

### 资源占用 · Resource usage

![资源占用对比 Resource usage](docs/images/resources.svg)

### 每帧开销 · Per-frame cost

![每帧开销对比 Per-frame cost](docs/images/frame.svg)

| 指标 · Metric | 原版 · Original | 优化版 · Optimized | 变化 · Change |
|---|---:|---:|---:|
| 插件 CPU · Plugin CPU | 156.5 ms/s | 55.2 ms/s | **−65%** |
| 插件内存分配 · Plugin allocations | 61.8 MB/s | 7.9 MB/s | **−87%** |
| 整个游戏内存分配 · Whole-game allocations | 96.7 MB/s | 42.3 MB/s | **−56%** |
| 0 代垃圾回收 · Gen-0 GCs | 121 /min | 53 /min | **−56%** |
| ImGui 窗口 · ImGui windows | 46 | 18 | **−61%** |
| 每帧绘制（平均）· Draw per frame (mean) | 0.238 ms | 0.206 ms | **−13%** |
| 每帧绘制（P95）· Draw per frame (p95) | 0.353 ms | 0.306 ms | **−13%** |
| 绘制尖峰 > 1 ms · Draw spikes > 1 ms | 21 /min | 12 /min | **−43%** |
| 平均帧率 · Average FPS | 89.7 | 89.1 | 无可测差异 · no measurable difference |

**关于帧率：** 在锁 90 帧的测试中，两个版本的平均帧率没有可测差异，帧率主要由游戏本身决定。优化版省下的是约 0.1 个 CPU 核心、过半的垃圾回收和约四成的 Umbra 绘制尖峰。这些余量在 CPU 吃紧的场景（人多、战斗、高帧率）里更有用，但我们还没有在这些场景下实测。

**About FPS:** with a 90 FPS cap, average frame rate showed no measurable difference between the two builds; frame rate is dominated by the game itself. What the optimized build saves is about 0.1 of a CPU core, over half of the garbage collections, and roughly 40% of Umbra's draw spikes. That headroom matters most when the CPU is busy (crowds, combat, high frame rates), but those scenarios have not been measured yet.

## 优化内容 · What changed

- 合并 Una.Drawing 上游的样式缓存，样式没变时不再每帧重算。<br>Merged the upstream Una.Drawing style cache, so unchanged styles are no longer recomputed every frame.
- 鼠标离组件较远、组件也不在交互状态时，不再每帧为它开一个 ImGui 窗口。<br>Widgets far from the mouse and not being interacted with no longer open an ImGui window every frame.
- 每次渲染只读一次系统时间；遍历子节点时用对象池代替 `ToArray()`，减少每帧的内存分配。<br>The clock is read once per render, and child traversal uses a pooled buffer instead of `ToArray()`, cutting per-frame allocations.

## 致谢与许可 · Credits & License

原作者 Una · 国服适配 QiongHHHZZZ、QianChangUwU · 性能优化 Siren<br>
Original author Una · CN adaptation QiongHHHZZZ, QianChangUwU · Performance work Siren

完整文档见 [Umbra 官方网站](https://una-xiv.github.io/umbra-docs)。本项目沿用原项目的 AGPL-3.0 许可证。<br>
Full documentation: [Umbra website](https://una-xiv.github.io/umbra-docs). Licensed under AGPL-3.0, the same as the original project.
