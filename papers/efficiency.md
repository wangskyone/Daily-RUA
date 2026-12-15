# Efficiency & Latency

[Back to Daily RUA](../README.md)

## Reviewed papers

These papers measure robot-use agent costs across reasoning, tool calls, scheduling and physical execution. [Policy-level comparisons](#related-references) are listed separately.

**WBC focus** · We prioritize studies of how agents schedule decisions, replan and send commands during whole-body motion. We distinguish the agent’s decision rate from the controller’s tracking rate.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-09 | [RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding](https://arxiv.org/abs/2612.15093) | Latent grounding · Multi-rate control · Sim-to-real | Reads motion targets from VLM latents using a trained probe and decouples planning from a 20 Hz controller. Reports sixfold faster successful completion than its strongest RUA baseline on unpaused LIBERO-PRO. |
| 2026-12-09 | [SpecRUA: Speculative Robot-Use Agents](https://arxiv.org/abs/2612.14929) | Speculation · End-to-end latency · Sim | Overlaps preparation of tool calls with model reasoning and robot execution. Reports up to 19.0% lower end-to-end latency and up to 20.3% fewer output tokens on LIBERO-Pro and RoboTwin. |
| 2026-12-08 | [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues and Quick Preemption](https://arxiv.org/abs/2612.13580) | Action queues · Early stopping · Fixed model weights | Generates reusable micro-actions during initial planning and queues them for execution. Cheap progress checks can advance or preempt the queue without regenerating every motion. |
| 2026-12-07 | [RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design](https://arxiv.org/abs/2612.11103) | Serving · Simulated accelerator · RoboDojo | Reports about 3,300 tokens/s for single-stream decoding in chip simulation. Its geometry and control tools reduce decode tokens per success by 65% in the reported RoboDojo comparison. |
| 2026-12-06 | [EVA: Geometry-Grounded Sparse Planning for Robotic Manipulation](https://arxiv.org/abs/2612.09399) | Sparse EEF waypoints · Real-robot trial time | RGB-D grounding lets the VLM issue several EEF poses per call. Across five physical tasks and 100 budgeted trials per method including failures, EVA averaged 58 seconds per trial versus 301 for Guava. |
| 2026-12-03 | [Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents](https://arxiv.org/abs/2612.05002) | ManipISA · Token cost per success · RoboDojo | The agent specifies geometric targets while the executor tracks motion and verifies arrival. On RoboDojo with DeepSeek Flash, ManipISA reports $0.459 per success including failed attempts, versus about $4.64 for the published uni-robot-agent baseline. [Code](https://github.com/Harbara-Ai/ManipISA) |
| 2026-12-02 | [ReSOAR: Towards Responsive and Self-organizing Agentic Robot Systems](https://arxiv.org/abs/2612.02952) | Event-driven scheduling · G1 · Real robot | Background visual checks can interrupt a walking task without calling the planner. The authors estimate 1.2 s from a gesture to a motion command on G1. The measured mean from the interrupt signal to command receipt is 146 ms across eight events. |
| 2026-11-25 | [SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator](https://arxiv.org/abs/2611.34750) | Sparse keyposes · Model calls · RoboDojo | The LLM outputs ordered 6-DoF EEF keyposes for a motion planner to interpolate. On 50 public RoboDojo episodes, SOLVE with GPT-6 Astra averaged 36 calls per episode versus 154 for Astra Direct, with 74% versus 26% success. [Project](https://serenos.github.io/solve-website/) |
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
