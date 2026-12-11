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

Each track lists its 10 newest archived papers, or all entries when fewer are available. Dates are first arXiv submissions, public report dates, or announcement dates when an arXiv submission date is unavailable. **Auto** marks title-and-abstract matches.

<!-- daily-rua:latest:start -->

### Training

[Full archive](papers/training.md)

| Date | Paper | Tags | Contribution or matched signals |
| --- | --- | --- | --- |
| 2026-12-10 | [Unified-RUA: Unifying Multimodal Reasoning and Continuous Trajectory Generation in a Robot-Use Agent](https://arxiv.org/abs/2612.16356) | Hybrid · Offline SFT · Control · Efficiency | A 4B model interleaves text/tool use with direct trajectory chunks produced in a single forward pass through the language head. Its first output token gates immediate action versus deliberation. |
| 2026-12-03 | [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021) | Harness-based · SFT + online RL · Sim-to-real · Efficiency | Fine-tunes Qwen on concise expert reasoning and tool-call traces, then runs online RL in simulation using a shared 3D perception and control harness. The authors report sub-second tool calls. [Code](https://github.com/roboterax/Fast-RUA) |
| 2026-11-13 | [Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562) | Native EEF/action · Simulation RL · Sim-to-real · Control | PEAR post-trains a reasoning model with robot-use RL. The model predicts the next EEF pose directly and is tested on unseen hardware, tasks, and instructions. |
| 2026-09-09 | [Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) | Harness-based · Fine-tuning and zero-shot · Data pipeline | The study fine-tunes small VLMs on discrete semantic action units and also evaluates frozen frontier models with the same interface. Its GUMI interface collects observation–action demonstrations from humans and agents. |

### Benchmarks & data

[Full archive](papers/benchmarks-and-data.md)

| Date | Paper | Tags | Contribution or matched signals |
| --- | --- | --- | --- |
| 2026-12-09 | [RobotArena∞ 360: Open-World Robot Evaluation with Simulation-Native Agentic Scoring](https://arxiv.org/abs/2612.15479) | Supporting evaluation pipeline · Real-to-sim · Agentic scoring | Builds interactive scenes from single images. A coding agent turns task descriptions into deterministic simulator-state checks for progress and success. |
| 2026-12-09 | [Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352) | RUA benchmark · Sim · Cross-day memory | Evaluates agents over ten consecutive workdays in six simulated workplaces, with persistent world state and a user simulator. Compares dialogue feedback with physical task verification. |
| 2026-12-09 | [RoboExam: A Shared-Task Benchmark for Robotic Components and Systems](https://arxiv.org/abs/2612.15228) | RUA benchmark · Sim + real-policy track · Bimanual | Compares VLM agents, world models, and robot policies on 24 tasks and 600 simulation cases. Decision replay tests how agents use forecasts when plans fail. |
| 2026-12-08 | [CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation](https://arxiv.org/abs/2612.13474) | Agent-driven data pipeline · Sim · Recovery | An agentic teacher branches from simulator snapshots, uses success and failure traces to refine reusable repairs, and collects short takeover trajectories for a standalone student policy. |
| 2026-12-07 | [RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks](https://arxiv.org/abs/2612.10561) | RUA benchmark · Sim · Active perception and recovery | Uses 240 humanoid tasks to test information gathering, memory, physical reasoning, and recovery both individually and in combination. |
| 2026-12-07 | [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | RUA benchmark · Sim · Bimanual · Recovery | Interleaves capability questions and physical execution on 24 bimanual tasks, separating 2D grounding, grasp-usable 3D localization, planning, and task progress under distribution shifts. |
| 2026-12-06 | [RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench](https://arxiv.org/abs/2612.09980) | RUA evaluation · Paired sim + real · Timing | Pairs nine hardware tasks with simulation and builds a 51-task bimanual exam. The simulator keeps running during model inference. |
| 2026-12-05 | [RoboMetriX: Benchmarking Metric-Constrained Manipulation for Vision-Language Models](https://arxiv.org/abs/2612.08560) | RUA benchmark · Sim · Metric constraints | Pairs measurement questions with manipulation in matched scenes across 20 tasks that vary length, angle, area, or volume targets. |
| 2026-12-04 | [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934) | Agent-driven data pipeline · Sim-to-real · Fast policy deployment | A development agent builds simulated environments, generates data, trains and evaluates policies, and iterates before deploying the resulting controller on a real robot. |
| 2026-12-03 | [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://arxiv.org/abs/2612.06252) | Agent-driven data pipeline · Sim-to-real | A coding agent writes demonstration generators, trains standalone robot policies, evaluates failures, and revises the data-generation code. The paper tests 25 tasks across nine benchmarks and demonstrates some zero-shot sim-to-real transfer. |

### Action & control

[Full archive](papers/action-and-control.md)

| Date | Paper | Tags | Contribution or matched signals |
| --- | --- | --- | --- |
| 2026-12-09 | [MobileRUA: An Agent Framework for Household Mobile Manipulation](https://arxiv.org/abs/2612.14377) | Mobile manipulation · Goal and motion primitives · Sim | Combines a cross-room map and reachability cues with two layers of primitives for bimanual household tasks. The paper evaluates the agent on BEHAVIOR-1K and RobotAgentBench. |
| 2026-12-08 | [Agentic Progress Estimation for Robotic Tasks](https://arxiv.org/abs/2612.13848) | Auto | Skills/tools |
| 2026-12-08 | [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | Harness optimization · Fixed model weights · Sim-to-real | Uses execution feedback to rewrite instructions and tools, then consolidates successful tool sequences into reusable skills. Its pre- and post-training stages update the harness around the model. |
| 2026-12-07 | [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | Auto | Skills/tools |
| 2026-12-04 | [SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860) | Auto | Skills/tools |
| 2026-11-30 | [Harness²: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation](https://arxiv.org/abs/2611.41846) | Learned skill primitives · Localizers · Sim-to-real | A coding agent trains stage-specific visuomotor skills and visual localizers in simulation. The VLM deploys these components for fine alignment and contact-rich execution. |
| 2026-11-24 | [PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents](https://arxiv.org/abs/2611.33144) | Code as policy · Skill library · Sim + real | Parallel agents search for task skills. A distillation stage composes candidate skills into an executable program, which is refined under randomized layouts and tested on two real bimanual platforms. |
| 2026-11-11 | [JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009) | Fixed harness · EEF commands · Sim | Isolates effects of episode history, early motion termination, experience reuse, and geometry on the same RoboDojo setup. |
| 2026-11-01 | [Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | Unified tools · EEF, IK/FK & motion planning · Sim + real | Maps common perception and motion calls to simulator and real-robot backends through adapters. Supports open-weight agent execution, further training, and hybrid configurations with a learned policy. [Code](https://github.com/Open-RUA/uni-robot-agent) · [IK/FK interface](https://github.com/Open-RUA/uni-robot-agent/blob/main/docs/integrations.md#coordinated-arm-targets) |
| 2026-10-04 | [RobotUse: Allocating Computation, Context, and Decisions](https://arxiv.org/abs/2610.04929) | Visual target and pose selection · Motion planning · Execution feedback | A VLM selects targets and poses while the backend handles geometry, motion planning, and control. Subagents condense subgoal interactions and a persistent playbook retains experience. [Project](https://robotuse-team.github.io/) |

### Efficiency

[Full archive](papers/efficiency.md)

| Date | Paper | Tags | Contribution or matched signals |
| --- | --- | --- | --- |
| 2026-12-09 | [RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding](https://arxiv.org/abs/2612.15093) | Latent grounding · Multi-rate control · Sim-to-real | Reads motion targets from VLM latents using a trained probe and decouples planning from a 20 Hz controller. Reports sixfold faster successful completion than its strongest RUA baseline on unpaused LIBERO-PRO. |
| 2026-12-09 | [SpecRUA: Speculative Robot-Use Agents](https://arxiv.org/abs/2612.14929) | Speculation · End-to-end latency · Sim | Overlaps preparation of tool calls with model reasoning and robot execution. Reports up to 19.0% lower end-to-end latency and up to 20.3% fewer output tokens on LIBERO-Pro and RoboTwin. |
| 2026-12-08 | [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues and Quick Preemption](https://arxiv.org/abs/2612.13580) | Action queues · Early stopping · Fixed model weights | Generates reusable micro-actions during initial planning and queues them for execution. Cheap progress checks can advance or preempt the queue without regenerating every motion. |
| 2026-12-07 | [RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design](https://arxiv.org/abs/2612.11103) | Serving · Simulated accelerator · RoboDojo | Reports about 3,300 tokens/s for single-stream decoding in chip simulation. Its geometry and control tools reduce decode tokens per success by 65% in the reported RoboDojo comparison. |
| 2026-11-23 | [ACAP: Asynchronous Coding Agents for Efficient Robot Control](https://arxiv.org/abs/2611.31205) | Asynchronous execution · Real-robot task time | Assigns reasoning and execution to independent control groups and coordinates physical dependencies. Reports a 28.2% reduction in task-balanced time cost versus its single-agent baseline across 72 real-world rollouts. |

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

The maintainer receives a daily shortlist for the four tracks. Selected papers are added to their archives after review. Run `python3 scripts/collect_papers.py --refresh-readme` to refresh the four tables. [GitHub Actions](https://github.com/wangskyone/Daily-RUA/actions/workflows/daily-papers.yml) checks that the homepage matches the archives.

Each archive includes an initial set of paper-level notes under **Reviewed papers**. To contribute a paper, open an issue or pull request with the paper link, its main contribution, and evidence for its training interface, setup, or timing metric where applicable.

For broader coverage of agentic robotics, world action models, VLA correction, and efficient VLA, see [Awesome VLA–WAM](https://github.com/wangskyone/awesome-VLA-WAM).
