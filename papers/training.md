# Robot LLM Training

[Back to Daily RUA](../README.md) · [Training labels](../README.md#reading-guide)

## Reviewed papers

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-10 | [Unified-RUA: Unifying Multimodal Reasoning and Continuous Trajectory Generation in a Robot-Use Agent](https://arxiv.org/abs/2612.16356) | Hybrid · Offline SFT · Control · Efficiency | A 4B model interleaves text/tool use with direct trajectory chunks produced in a single forward pass through the language head. Its first output token gates immediate action versus deliberation. |
| 2026-12-03 | [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021) | Harness-based · SFT + online RL · Sim-to-real · Efficiency | Fine-tunes Qwen on concise expert reasoning and tool-call traces, then runs online RL in simulation using a shared 3D perception and control harness. The authors report sub-second tool calls. [Code](https://github.com/roboterax/Fast-RUA) |
| 2026-11-13 | [Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562) | Native EEF/action · Simulation RL · Sim-to-real · Control | PEAR post-trains a reasoning model with robot-use RL. The model predicts the next EEF pose directly and is tested on unseen hardware, tasks, and instructions. |
| 2026-09-09 | [Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) | Harness-based · Fine-tuning and zero-shot · Data pipeline | The study fine-tunes small VLMs on discrete semantic action units and also evaluates frozen frontier models with the same interface. Its GUMI interface collects observation–action demonstrations from humans and agents. |

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches. The date is the first submission date when available or the arXiv announcement date otherwise.

<!-- daily-rua:auto:start -->

No automatic matches yet.

<!-- daily-rua:auto:end -->
