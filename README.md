<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/workbench-dark.svg">
  <img src="assets/workbench-light.svg" alt="crafcat7's workbench: low-level systems, local AI, GPU compute and performance" width="960">
</picture>

I build across the stack, with a particular interest in what happens close to the hardware. Lately, most of my time goes into local inference: where the weights live, when they move, and how to keep the CPU and GPU busy without wasting memory.

## /01 &nbsp; On the bench

| Project | What I'm working on |
| :--- | :--- |
| [**ncnn-MoE-Runtime**](https://github.com/crafcat7/ncnn-MoE-Runtime) · C++ | Local dense and MoE inference on CPU and Vulkan, with configurable memory budgets and expert residency. |
| [**Sukima**](https://github.com/crafcat7/sukima) · C++ / GLSL | Small Vulkan building blocks for overlapping uploads and compute, and prefetching shader tiles. |

A few questions I keep coming back to:

- How much memory traffic can we avoid without changing the model's output?
- When does moving work to the GPU actually save time?
- Where should the runtime stop being clever and let the caller decide?

## /02 &nbsp; Other instruments

| Project | What it does |
| :--- | :--- |
| [**Peakmon**](https://github.com/crafcat7/Peakmon) · Swift | Native macOS menu-bar and dashboard monitor. System metrics stay on the device. |
| [**Adaptive Replacement Cache**](https://github.com/crafcat7/adaptive-replacement-cache) · C | An implementation of ARC with a benchmark against LRU and LFU. |

## /03 &nbsp; Upstream

I also contribute fixes and implementation work to the projects I use. A few examples:

- **[Apache NuttX](https://github.com/apache/nuttx)** — [9P socket support](https://github.com/apache/nuttx/pull/15597), [recursive spinlock fix](https://github.com/apache/nuttx/pull/15560)
- **[ncnn](https://github.com/Tencent/ncnn)** — [SwiGLU activation](https://github.com/Tencent/ncnn/pull/7287), [Vulkan workgroup cooperative-matrix fix](https://github.com/Tencent/ncnn/pull/7450)
- **[UnQLite](https://github.com/symisc/unqlite)** — [explicit O_CLOEXEC](https://github.com/symisc/unqlite/pull/166)

## /04 &nbsp; Field notes

I write about the experiments behind the code: the baseline, the paths that did not work, and the changes that survived.

- [ncnn-MoE-Runtime：端侧 MoE 的权重加载、缓存与调度](https://zhuanlan.zhihu.com/p/2106137470362449061) · 中文
- [Technical public writing](https://github.com/crafcat7/skills/tree/main/technical-public-writing) · My engineering writing conventions

[More writing on Zhihu ↗](https://www.zhihu.com/people/ehsly)

<details>
  <summary><b>Toolbox</b></summary>

  **Languages:** C, C++, Rust, Python, Lua, Swift

  **Tools:** Linux, Git, Vulkan, CMake

  **Interests:** caching, RTOS kernels, file systems, inference runtimes, Vulkan compute and debugging tools.

</details>

---

*Stay hungry. Stay foolish.*
