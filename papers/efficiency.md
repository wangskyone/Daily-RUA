# Efficiency & Latency

[Back to Daily RUA](../README.md)

## Reviewed papers

These papers measure robot-use agent costs across reasoning, tool calls, scheduling and physical execution. [Policy-level comparisons](#related-references) are listed separately.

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

No automatic matches yet.

<!-- daily-rua:auto:end -->

## Related references

These studies provide comparison points for learned robot policies. The main table tracks the cost and latency of robot-use agents.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-09 | [Steer-S1: Scaling World-Action Models via Steerability Pretraining](https://arxiv.org/abs/2612.15277) | WAM reference · RoboDojo · Episode time | A world-action model executes VLM guidance. Compared with direct VLM control on RoboDojo, it uses over 96% fewer VLM tokens and reports up to a 22× episode speedup. |
| 2026-10-22 | [LAGEN: Are Vision-Language Agents Latency Aware?](https://arxiv.org/abs/2612.08038) | VLA reference · Delay replay · Real-time simulation | Profiles and replays inference delays during policy training. Across 12 environments on an RTX 3090, the median real-time return was 6.6% of the zero-latency return. |
