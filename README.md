# Real-Time 3D Performance Engineering
## 实时 3D 性能工程

### English

An AI agent skill for planning and optimizing real-time 3D experiences, from the first modeling decision to the final performance regression test.

It turns performance from late-stage cleanup into a measurable production workflow:

- **Before modeling:** define device-specific performance budgets, build a representative prototype, establish asset contracts, and validate each production stage.
- **After modeling:** profile the real bottleneck, eliminate unnecessary work, apply view-aware geometry and rendering optimizations, and verify each reversible improvement.
- **At runtime:** use demand-driven loading, bounded prewarming, interaction-priority scheduling, and stable quality adaptation.

The skill is engine-agnostic and applies to interactive 3D websites, realtime engines, visualizers, simulations, and virtual environments. It includes glTF/GLB asset auditing and frame-time comparison utilities. It favors visual fidelity, truthful measurement, and stable frame times over arbitrary polygon counts or average FPS.

**Core principle:** design for performance before production; optimize only where evidence shows a meaningful benefit.

### 中文

面向 AI Agent 的通用实时 3D 性能工程 Skill，从建模之前的性能规划，到项目完成后的诊断、优化与验收。

- **建模前：** 制定目标设备的性能预算，制作代表性原型，建立资产规范，在每个生产阶段验证表现。
- **建模后：** 实测瓶颈，优先消除无效工作，根据可见性和屏幕误差优化模型与渲染，并验证每项可回退的改动。
- **运行时：** 按需加载、有限预热、交互优先调度，以及稳定的画质自适应。

不绑定具体项目或渲染引擎，适用于网页 3D、实时引擎、三维可视化、仿真及虚拟场景。附带 glTF/GLB 资产审计和帧时间统计工具。重视视觉保真、真实测量与稳定帧时间，而非盲目追求低面数或平均 FPS。

**核心理念：在制作之前设计性能，用证据决定优化，达标即停止。**

### Use / 使用

Load the `realtime-3d-performance` skill in a compatible AI agent. The entry point is [SKILL.md](SKILL.md); supporting references are loaded on demand. For Codex, install the skill folder in its configured skills directory and invoke `$realtime-3d-performance`.

在支持 Agent Skill 的 AI 中加载该技能目录即可。技能入口为 [SKILL.md](SKILL.md)，内部指令全部为英文，参考资料按需读取。
