<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-chibi-dark.svg">
  <img src="assets/terminal-chibi-light.svg" alt="crafcat7's retro terminal profile: a chibi cat-eared pixel character, systems development, local inference and Vulkan compute" width="960">
</picture>

I build across the stack, with a particular interest in what happens close to the hardware. Lately, I'm working on local inference: where the weights live, when they move, and how to keep the CPU and GPU busy without wasting memory.

## `$ ls projects/`

| Project | What lives here |
| :--- | :--- |
| [**ncnn-MoE-Runtime/**](https://github.com/crafcat7/ncnn-MoE-Runtime) | Local dense and MoE inference on CPU and Vulkan; configurable expert residency and memory budgets. |
| [**sukima/**](https://github.com/crafcat7/sukima) | Vulkan building blocks for overlapping host uploads and compute, and prefetching shader tiles. |
| [**Peakmon/**](https://github.com/crafcat7/Peakmon) | Native macOS menu-bar and dashboard monitor. Metrics stay on the device. |
| [**adaptive-replacement-cache/**](https://github.com/crafcat7/adaptive-replacement-cache) | C implementation of ARC, with benchmarks against LRU and LFU. |

## `$ tail -f ~/dev.log`

<sub>Live from public GitHub repositories · refreshed daily when there are changes · [workflow](https://github.com/crafcat7/crafcat7/actions/workflows/refresh-profile.yml)</sub>

**Latest releases by project**

<!-- BEGIN: releases -->
- `2026-11-02` [Peakmon 20261102](https://github.com/crafcat7/Peakmon/releases/tag/20261102) · release
<!-- END: releases -->

**Latest project commits**

<!-- BEGIN: commits -->
- `2026-12-23` [ncnn-MoE-Runtime c03f3ee](https://github.com/crafcat7/ncnn-MoE-Runtime/commit/c03f3eea874c7ba048c795d8aa3d6312a5afb80f) · Merge pull request #46 from crafcat7/feat/cpu-vulkan-inference
- `2026-12-23` [sukima 590222d](https://github.com/crafcat7/sukima/commit/590222ddfaf52db4198792c6f4843a2fb79b09ef) · Merge pull request #1 from futz12/codex/binary-fence
- `2026-11-03` [Peakmon f283740](https://github.com/crafcat7/Peakmon/commit/f283740f5762a34718e360f16d9fd9e88699fbd0) · Merge pull request #16 from crafcat7/peakmon/1.7.1
- `2026-04-07` [adaptive-replacement-cache feab8ea](https://github.com/crafcat7/adaptive-replacement-cache/commit/feab8ea1a469a58b30fd17055708ad827328d9f9) · Update README.md
<!-- END: commits -->

**Recently merged upstream PRs**

<!-- BEGIN: upstream -->
- `2026-12-21` [Tencent/ncnn #7450](https://github.com/Tencent/ncnn/pull/7450) · vulkan: fix LocalSizeId ordering for workgroup cooperative matrices
- `2026-11-24` [Tencent/ncnn #7287](https://github.com/Tencent/ncnn/pull/7287) · add SwiGLU gated activation layer
- `2026-11-09` [Tencent/ncnn #7200](https://github.com/Tencent/ncnn/pull/7200) · Add architecture-specific SIMD and packed FP32 paths for GLU
- `2026-11-05` [Tencent/ncnn #7036](https://github.com/Tencent/ncnn/pull/7036) · arm: optimize CumulativeSum with NEON Kogge-Stone prefix scan
- `2026-10-23` [symisc/unqlite #166](https://github.com/symisc/unqlite/pull/166) · unqlite:enable O\_CLOEXEC explicit
- `2026-10-07` [Tencent/ncnn #6762](https://github.com/Tencent/ncnn/pull/6762) · x86: optimize permute with SIMD
<!-- END: upstream -->

## `$ cat notes.md`

I keep notes on the experiments behind the code: the baseline, the paths that didn't work, and the changes that survived.

- [ncnn-MoE-Runtime：端侧 MoE 的权重加载、缓存与调度](https://zhuanlan.zhihu.com/p/2106137470362449061) · 中文
- [Technical public writing](https://github.com/crafcat7/skills/tree/main/technical-public-writing) · My engineering writing conventions
- [More writing on Zhihu ↗](https://www.zhihu.com/people/ehsly)

<details>
  <summary><b>Earlier upstream contributions &amp; toolbox</b></summary>

  - [Apache NuttX](https://github.com/apache/nuttx): [9P socket support](https://github.com/apache/nuttx/pull/15597), [recursive spinlock fix](https://github.com/apache/nuttx/pull/15560)

  **Tools:** Linux, Git, Vulkan, CMake.

  **Interests:** caching, RTOS kernels, file systems, inference runtimes, GPU compute and debugging tools.

</details>
