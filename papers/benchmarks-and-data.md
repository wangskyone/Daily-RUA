# Benchmarks & Data Curation

[Back to Daily RUA](../README.md)

## Reviewed papers

Each entry introduces a benchmark, builds evaluation environments or generates verifiable tasks for robot agents. [Data pipelines](#related-references) are listed separately.

Dates are first arXiv submissions or the public release date for the RoboWild technical report.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-09 | [Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352) | RUA benchmark · Sim · Cross-day memory | Evaluates agents over ten consecutive workdays in six simulated workplaces, with persistent world state and a user simulator. Compares dialogue feedback with physical task verification. |
| 2026-12-09 | [RoboExam: A Shared-Task Benchmark for Robotic Components and Systems](https://arxiv.org/abs/2612.15228) | RUA benchmark · Sim + real-policy track · Bimanual | Compares VLM agents, world models, and robot policies on 24 tasks and 600 simulation cases. Decision replay tests how agents use forecasts when plans fail. |
| 2026-12-09 | [RobotArena∞ 360: Open-World Robot Evaluation with Simulation-Native Agentic Scoring](https://arxiv.org/abs/2612.15479) | Supporting evaluation pipeline · Real-to-sim · Agentic scoring | Builds interactive scenes from single images. A coding agent turns task descriptions into deterministic simulator-state checks for progress and success. |
| 2026-12-07 | [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | RUA benchmark · Sim · Bimanual · Recovery | Interleaves capability questions and physical execution on 24 bimanual tasks, separating 2D grounding, grasp-usable 3D localization, planning, and task progress under distribution shifts. |
| 2026-12-07 | [RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks](https://arxiv.org/abs/2612.10561) | RUA benchmark · Sim · Active perception and recovery | Uses 240 humanoid tasks to test information gathering, memory, physical reasoning, and recovery both individually and in combination. |
| 2026-12-06 | [RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench](https://arxiv.org/abs/2612.09980) | RUA evaluation · Paired sim + real · Timing | Pairs nine hardware tasks with simulation and builds a 51-task bimanual exam. The simulator keeps running during model inference. |
| 2026-12-05 | [RoboMetriX: Benchmarking Metric-Constrained Manipulation for Vision-Language Models](https://arxiv.org/abs/2612.08560) | RUA benchmark · Sim · Metric constraints | Pairs measurement questions with manipulation in matched scenes across 20 tasks that vary length, angle, area, or volume targets. |
| 2026-12-02 | [A Pilot of Robots’ Last Exam](https://arxiv.org/abs/2612.04318) | RUA benchmark · Sim · Workplace workflows | Tests whether agents can complete multi-step jobs with physical prerequisites across eight evaluated pilot workplaces. |
| 2026-12-01 | [RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents](https://arxiv.org/abs/2612.02012) | RUA benchmark · Sim · Procedural generation | Composes reusable mechanisms into levels across five difficulty tiers. Symbolic planning and physics replay verify solutions and measure progress. |
| 2026-12-01 | [RoboSimReady: Can Coding Agents Construct Simulation from Real Observation for Robot Interaction?](https://arxiv.org/abs/2612.00957) | Benchmark construction · Real-to-sim · Two engines | Tests whether agents can turn scene videos, object references and demonstrations into usable simulators. Executable checks test loading, contact stability, articulation, grasping and demonstration replay. [Project](https://robosimready.github.io/) |
| 2026-11-27 | [RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies](https://arxiv.org/abs/2611.37041) | RUA benchmark · Sim · Cross-task memory · Data curation | Later tasks depend on earlier observations and actions. A coding agent generates and replay-verifies manipulation programs, yielding 1,700 demonstrations across 17 task suites. |
| 2026-11-26 | [LEAF: Do Agent-as-Policy Robots Notice and Fix Their Own Failures?](https://arxiv.org/abs/2611.36670) | RUA benchmark · Failure recovery · Repeated attempts | Uses 40 manipulation tasks with hidden traps, scoring clean success, repair within one attempt, and recovery across attempts against memory-free retries. |
| 2026-11-24 | [RoboARC: Physical Puzzles for Robotic Manipulation under Spatial Constraints](https://arxiv.org/abs/2611.33390) | RUA benchmark · Sim · Geometry | Tests 90 physical puzzles on three MuJoCo robots. The standard protocol provides camera and proprioceptive observations for one attempt without resets. |
| 2026-11-23 | [RUIBench: What Makes a Good Robot-Use Interface?](https://arxiv.org/abs/2611.31115) | RUA benchmark · Sim + real · Action interfaces | Compares 13 interfaces with common perception and control on 30 simulation tasks and 650 real-robot episodes. [Project](https://showlab.github.io/RUIBench/) |
| 2026-11-23 | [RoboInF: A Benchmark for Instruction Fidelity in Robotic Manipulation](https://arxiv.org/abs/2611.30555) | Sim · Instruction fidelity · RoboInF-4K | Varies instructions while holding initial conditions fixed across eight tasks. Checkers inspect trajectories, contacts and event order as well as the final goal. The dataset includes 4,242 expert demonstrations. |
| 2026-11-21 | [RoboWild: Can Frontier Models Generalize to Robot Use in the Wild?](https://robowild.xlang.ai/) | RUA benchmark · Sim · Technical report | Evaluates 341 task–embodiment instances across 38 furnished environments, including transfer across four robot embodiments. [Code and report](https://github.com/xlang-ai/RoboWild) |
| 2026-11-09 | [Embodied First Exam](https://arxiv.org/abs/2611.12177) | RUA benchmark · Sim · Direct control, code, and policy training | Provides 1,156 tasks across 35 suites and 47 robots. Standard, real-time, and privileged settings vary observations, timing, and reset access. |
| 2026-11-05 | [RoboARCade: Benchmarking Agentic Robot Control](https://arxiv.org/abs/2611.08209) | RUA benchmark · Sim · In-context adaptation | Uses a shared MuJoCo backend across three embodiments to measure long-horizon manipulation, memory, and precise execution under varied initial conditions. |
| 2026-11-02 | [RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild](https://arxiv.org/abs/2611.02497) | Real-robot benchmark · Distributed evaluation | Runs blinded pairwise comparisons of frontier agents and learned policies at 124 sites with standardized policy serving and evaluation. |
| 2026-10-26 | [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649) | RUA benchmark · Real-to-sim · Household autonomy | Builds 50 interactive household layouts with atomic, short- and long-horizon tasks and open-ended scenarios. |
| 2026-10-25 | [LLM4Robot-Bench: How Far Can GPT-6 Astra Go in Robotic Manipulation? A Hierarchical, Paired Sim-Real Benchmark](https://arxiv.org/abs/2610.34527) | RUA benchmark · Paired sim + real · Contact-rich control | Tests 16 matched household tasks across geometric alignment, sustained force regulation, and coordinated changes in contact. |
| 2026-10-21 | [TARSphere: A Robot-Oriented Full-Stack Framework for Long-Horizon Embodied Agents in Evolving Physical and Social Environments](https://arxiv.org/abs/2610.30043) | RUA benchmark · Sim · Agent-in-the-loop curation | Curates 360 long-horizon episodes across 30 indoor scenes, including changes in task instructions, physical disturbances, and human coordination. |
| 2026-10-19 | [Embodied Playground: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning](https://arxiv.org/abs/2610.27039) | RUA benchmark · Sim · Long horizon | Offers 410 environments with a 100-task core split. Independent checks score completion, rule compliance, and whether physical execution was valid. |
| 2026-10-07 | [RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments](https://arxiv.org/abs/2610.10409) | RUA benchmark · Sim · Multi-embodiment | Provides 84 simulation tasks with executable success checks and interaction budgets, spanning manipulation, mobile manipulation, locomotion, driving, and aerial control. |
| 2026-09-30 | [LIBERO-Agent: Evaluating General-Purpose Agents for Direct Embodied Manipulation](https://arxiv.org/abs/2609.39507) | RUA benchmark · Sim · Native action interface | Integrates 200 tasks and a 30-task primary suite. Agents choose observations and issue native actions across short and long horizons. |
| 2026-09-27 | [CodeActionBench: Evaluating Agentic Code-as-Policy for Embodied Manipulation](https://arxiv.org/abs/2609.33807) | RUA benchmark · Code as policy · Sim | Uses 25 manipulation tasks with RGB observations, calibrated geometry, and bounded motion. A hidden verifier grades the physical outcome of agent-written code. |
| 2026-07-05 | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) | Supporting benchmark · Sim + real | Compares generalist manipulation systems including RUAs across generalization, memory, precision, long-horizon, and open tasks. [Code](https://github.com/robodojo-benchmark/RoboDojo) |
| 2026-04-10 | [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860) | Supporting benchmark · Sim · Task generation | Creates scenes and tasks through human authoring and LLM-assisted generation. RoboLab-120 groups tasks by visual, procedural, and relational competencies and supports controlled perturbations. |

For a shared tool-based interface for real and simulated demonstration collection, see **Show-Harness / GUMI** in [Robot LLM Training](training.md#reviewed-papers).

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches. The date is the first submission date when available or the arXiv announcement date otherwise.

<!-- daily-rua:auto:start -->

No automatic matches yet.

<!-- daily-rua:auto:end -->

## Related references

These data pipelines collect demonstrations or train controllers. The benchmark list above covers new evaluation suites and benchmark construction.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-10 | [CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies](https://arxiv.org/abs/2612.16912) | Data pipeline · Sim-to-real · Bimanual | Successful program traces supply intermediate states for an RL teacher. Its demonstrations and corrections train a visuomotor student deployed on a real mobile dual-arm robot. |
| 2026-12-08 | [CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation](https://arxiv.org/abs/2612.13474) | Agent-driven data pipeline · Sim · Recovery | An agentic teacher branches from simulator snapshots, uses success and failure traces to refine reusable repairs, and collects short takeover trajectories for a standalone student policy. |
| 2026-12-04 | [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934) | Agent-driven data pipeline · Sim-to-real · Fast policy deployment | A development agent builds simulated environments, generates data, trains and evaluates policies, and iterates before deploying the resulting controller on a real robot. |
| 2026-12-03 | [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://arxiv.org/abs/2612.06252) | Agent-driven data pipeline · Sim-to-real | A coding agent writes demonstration generators, trains standalone robot policies, evaluates failures, and revises the data-generation code. The paper tests 25 tasks across nine benchmarks and demonstrates some zero-shot sim-to-real transfer. |
| 2024-03-19 | [DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://arxiv.org/abs/2403.12945) | Supporting data pipeline · Real · Teleoperation | A distributed real-robot collection protocol produced about 76,000 demonstrations across 564 scenes. Its robot trajectories can complement agent-specific traces in a real-data pipeline. [Data](https://droid-dataset.github.io/) |
| 2023-10-26 | [MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations](https://arxiv.org/abs/2310.17596) | Supporting data pipeline · Sim · Demonstration adaptation | Adapts about 200 seed demonstrations to varied scenes, object instances, and arms, yielding over 50,000 trajectories across 18 tasks. [Project](https://mimicgen.github.io/) |
