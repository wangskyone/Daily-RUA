<h1 align="center">Daily RUA</h1>

<p align="center">
  <strong>Robot-Use Agents · Training · Data · Control · Efficiency</strong><br>
  A paper index for language and reasoning models that operate robots in closed loop.
</p>

<p align="center">
  <a href="#latest-papers">Latest papers</a> · <a href="#paper-index">Full archives</a> ·
  <a href="https://github.com/wangskyone/awesome-VLA-WAM">Awesome VLA–WAM</a>
</p>

## Latest papers

The 10 newest entries across all four tracks. Dates are first arXiv submissions, public report dates, or announcement dates when an arXiv submission date is unavailable. **Auto** marks title-and-abstract matches.

<!-- daily-rua:latest:start -->

| Date | Paper | Track | Tags | Contribution or matched signals |
| --- | --- | --- | --- | --- |
| 2026-12-10 | [Unified-RUA: Unifying Multimodal Reasoning and Continuous Trajectory Generation in a Robot-Use Agent](https://arxiv.org/abs/2612.16356) | [Training](papers/training.md) | Hybrid · Offline SFT · Control · Efficiency | A 4B model interleaves text/tool use with direct trajectory chunks produced in a single forward pass through the language head. Its first output token gates immediate action versus deliberation. |
| 2026-12-09 | [RobotArena∞ 360: Open-World Robot Evaluation with Simulation-Native Agentic Scoring](https://arxiv.org/abs/2612.15479) | [Benchmarks & data](papers/benchmarks-and-data.md) | Supporting evaluation pipeline · Real-to-sim · Agentic scoring | Builds interactive scenes from single images. A coding agent turns task descriptions into deterministic simulator-state checks for progress and success. |
| 2026-12-09 | [Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352) | [Benchmarks & data](papers/benchmarks-and-data.md) | RUA benchmark · Sim · Cross-day memory | Evaluates agents over ten consecutive workdays in six simulated workplaces, with persistent world state and a user simulator. Compares dialogue feedback with physical task verification. |
| 2026-12-09 | [RoboExam: A Shared-Task Benchmark for Robotic Components and Systems](https://arxiv.org/abs/2612.15228) | [Benchmarks & data](papers/benchmarks-and-data.md) | RUA benchmark · Sim + real-policy track · Bimanual | Compares VLM agents, world models, and robot policies on 24 tasks and 600 simulation cases. Decision replay tests how agents use forecasts when plans fail. |
| 2026-12-09 | [RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding](https://arxiv.org/abs/2612.15093) | [Efficiency](papers/efficiency.md) | Latent grounding · Multi-rate control · Sim-to-real | Reads motion targets from VLM latents using a trained probe and decouples planning from a 20 Hz controller. Reports sixfold faster successful completion than its strongest RUA baseline on unpaused LIBERO-PRO. |
| 2026-12-09 | [SpecRUA: Speculative Robot-Use Agents](https://arxiv.org/abs/2612.14929) | [Efficiency](papers/efficiency.md) | Speculation · End-to-end latency · Sim | Overlaps preparation of tool calls with model reasoning and robot execution. Reports up to 19.0% lower end-to-end latency and up to 20.3% fewer output tokens on LIBERO-Pro and RoboTwin. |
| 2026-12-09 | [MobileRUA: An Agent Framework for Household Mobile Manipulation](https://arxiv.org/abs/2612.14377) | [Action & control](papers/action-and-control.md) | Mobile manipulation · Goal and motion primitives · Sim | Combines a cross-room map and reachability cues with two layers of primitives for bimanual household tasks. The paper evaluates the agent on BEHAVIOR-1K and RobotAgentBench. |
| 2026-12-08 | [Agentic Progress Estimation for Robotic Tasks](https://arxiv.org/abs/2612.13848) | [Action & control](papers/action-and-control.md) | Auto | Skills/tools |
| 2026-12-08 | [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues and Quick Preemption](https://arxiv.org/abs/2612.13580) | [Efficiency](papers/efficiency.md) | Action queues · Early stopping · Fixed model weights | Generates reusable micro-actions during initial planning and queues them for execution. Cheap progress checks can advance or preempt the queue without regenerating every motion. |
| 2026-12-08 | [CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation](https://arxiv.org/abs/2612.13474) | [Benchmarks & data](papers/benchmarks-and-data.md) | Agent-driven data pipeline · Sim · Recovery | An agentic teacher branches from simulator snapshots, uses success and failure traces to refine reusable repairs, and collects short takeover trajectories for a standalone student policy. |

<!-- daily-rua:latest:end -->

## Paper index

| Track | What to look for | Archive |
| --- | --- | --- |
| **Robot LLM Training** | Post-training on tool or skill calls, direct EEF/action prediction, and models that support both interfaces. | [Training](papers/training.md) |
| **Benchmarks & Data Curation** | RUA-specific evaluation, reusable manipulation benchmarks, and scalable simulation or real-robot data pipelines. | [Benchmarks & data](papers/benchmarks-and-data.md) |
| **Action Generation & Control** | EEF poses, trajectory generation, inverse/forward kinematics (IK/FK), executable programs, and skill or tool primitives. | [Action & control](papers/action-and-control.md) |
| **Efficiency & Latency** | Decision and tool-call latency, asynchronous execution, inference cost, and end-to-end task time. | [Efficiency](papers/efficiency.md) |

## Reading guide

- **Harness-based** training adapts the agent model to an external tool or primitive interface. A call to a predefined `move_eef` tool can carry coordinates and still belongs to this category.
- **Native EEF/action** training makes EEF (end-effector) poses, joint actions, or trajectories the model's direct output. A low-level controller or IK solver may still execute those outputs.
- **Hybrid** training supports both direct action generation and external tool or skill use. **Training unclear** flags cases where the abstract gives too little detail. The index also identifies work that trains a separate controller, skill, or localizer, or optimizes a harness around fixed model weights.
- Benchmark and data entries distinguish RUA-specific evaluation from supporting resources, and identify simulation and real-robot settings when documented. Latency entries identify what was timed and the evaluation setting when reported.

## Daily updates

The [GitHub Actions workflow](https://github.com/wangskyone/Daily-RUA/actions/workflows/daily-papers.yml) checks arXiv daily at **09:17 Asia/Shanghai**. It uses the latest robotics, AI, and computer vision announcements plus a seven-day arXiv search to catch recent papers. New records are deduplicated by version-independent arXiv ID and listed in one primary archive with cross-topic tags. The same workflow refreshes the latest-paper table from the archives.

Each archive includes an initial set of paper-level notes under **Reviewed papers**. To contribute a paper, open an issue or pull request with the paper link, its main contribution, and evidence for its training interface, setup, or timing metric where applicable.

For broader coverage of agentic robotics, world action models, VLA correction, and efficient VLA, see [Awesome VLA–WAM](https://github.com/wangskyone/awesome-VLA-WAM).
