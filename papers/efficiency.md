# Efficiency & Latency

[Back to Daily RUA](../README.md)

## Reviewed papers

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-09 | [RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding](https://arxiv.org/abs/2612.15093) | Latent grounding · Multi-rate control · Sim-to-real | Reads motion targets from VLM latents using a trained probe and decouples planning from a 20 Hz controller. Reports sixfold faster successful completion than its strongest RUA baseline on unpaused LIBERO-PRO. |
| 2026-12-09 | [SpecRUA: Speculative Robot-Use Agents](https://arxiv.org/abs/2612.14929) | Speculation · End-to-end latency · Sim | Overlaps preparation of tool calls with model reasoning and robot execution. Reports up to 19.0% lower end-to-end latency and up to 20.3% fewer output tokens on LIBERO-Pro and RoboTwin. |
| 2026-12-08 | [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues and Quick Preemption](https://arxiv.org/abs/2612.13580) | Action queues · Early stopping · Fixed model weights | Generates reusable micro-actions during initial planning and queues them for execution. Cheap progress checks can advance or preempt the queue without regenerating every motion. |
| 2026-12-07 | [RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design](https://arxiv.org/abs/2612.11103) | Serving · Simulated accelerator · RoboDojo | Reports about 3,300 tokens/s for single-stream decoding in chip simulation. Its geometry and control tools reduce decode tokens per success by 65% in the reported RoboDojo comparison. |
| 2026-11-23 | [ACAP: Asynchronous Coding Agents for Efficient Robot Control](https://arxiv.org/abs/2611.31205) | Asynchronous execution · Real-robot task time | Assigns reasoning and execution to independent control groups and coordinates physical dependencies. Reports a 28.2% reduction in task-balanced time cost versus its single-agent baseline across 72 real-world rollouts. |

See **Fast-RUA** for sub-second tool calls and **Unified-RUA** for single-pass trajectory chunks in [Robot LLM Training](training.md#reviewed-papers).

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches. The date is the first submission date when available or the arXiv announcement date otherwise.

<!-- daily-rua:auto:start -->

| Date | Paper | Tags | Matched signals |
| --- | --- | --- | --- |
| 2026-12-04 | [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934) | Auto | Efficient execution |

<!-- daily-rua:auto:end -->
