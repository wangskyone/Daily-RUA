# Benchmarks & Data Curation

[Back to Daily RUA](../README.md)

## Reviewed papers

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-09 | [Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352) | RUA benchmark · Sim · Cross-day memory | Evaluates agents over ten consecutive workdays in six simulated workplaces, with persistent world state and a user simulator. Compares dialogue feedback with physical task verification. |
| 2026-12-08 | [CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation](https://arxiv.org/abs/2612.13474) | Agent-driven data pipeline · Sim · Recovery | An agentic teacher branches from simulator snapshots, uses success and failure traces to refine reusable repairs, and collects short takeover trajectories for a standalone student policy. |
| 2026-12-07 | [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | RUA benchmark · Sim · Bimanual · Recovery | Tests 24 bimanual tasks with visual, semantic, and behavioral shifts. It interleaves visual questions with execution and measures both capability scores and actual task progress. |
| 2026-12-04 | [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934) | Agent-driven data pipeline · Sim-to-real · Fast policy deployment | A development agent builds simulated environments, generates data, trains and evaluates policies, and iterates before deploying the resulting controller on a real robot. |
| 2026-12-03 | [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://arxiv.org/abs/2612.06252) | Agent-driven data pipeline · Sim-to-real | A coding agent writes demonstration generators, trains standalone robot policies, evaluates failures, and revises the data-generation code. The paper tests 25 tasks across nine benchmarks and demonstrates some zero-shot sim-to-real transfer. |
| 2026-10-21 | [TARSphere: A Robot-Oriented Full-Stack Framework for Long-Horizon Embodied Agents in Evolving Physical and Social Environments](https://arxiv.org/abs/2610.30043) | RUA benchmark · Sim · Agent-in-the-loop curation | Curates 360 long-horizon episodes across 30 indoor scenes, including changes in task instructions, physical disturbances, and human coordination. |
| 2026-10-07 | [RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments](https://arxiv.org/abs/2610.10409) | RUA benchmark · Sim · Multi-embodiment | Provides 84 simulation tasks with executable success checks and interaction budgets, spanning manipulation, mobile manipulation, locomotion, driving, and aerial control. |
| 2026-07-05 | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) | Supporting benchmark · Sim + real | Compares generalist manipulation systems including RUAs across generalization, memory, precision, long-horizon, and open tasks. [Code](https://github.com/robodojo-benchmark/RoboDojo) |
| 2026-04-10 | [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860) | Supporting benchmark · Sim · Task generation | Creates scenes and tasks through human authoring and LLM-assisted generation. RoboLab-120 groups tasks by visual, procedural, and relational competencies and supports controlled perturbations. |
| 2024-03-19 | [DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://arxiv.org/abs/2403.12945) | Supporting data pipeline · Real · Teleoperation | A distributed real-robot collection protocol produced about 76,000 demonstrations across 564 scenes. Its robot trajectories can complement agent-specific traces in a real-data pipeline. [Data](https://droid-dataset.github.io/) |
| 2023-10-26 | [MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations](https://arxiv.org/abs/2310.17596) | Supporting data pipeline · Sim · Demonstration adaptation | Adapts about 200 seed demonstrations to varied scenes, object instances, and arms, yielding over 50,000 trajectories across 18 tasks. [Project](https://mimicgen.github.io/) |

For a shared tool-based interface for real and simulated demonstration collection, see **Show-Harness / GUMI** in [Robot LLM Training](training.md#reviewed-papers).

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches. The date is the first submission date when available or the arXiv announcement date otherwise.

<!-- daily-rua:auto:start -->

| Date | Paper | Tags | Matched signals |
| --- | --- | --- | --- |
| 2026-12-10 | [RoboExam: A Shared-Task Benchmark for Robotic Components and Systems](https://arxiv.org/abs/2612.15228) | Auto · Sim mentioned · Real mentioned · Control · Announced | Benchmark |

<!-- daily-rua:auto:end -->
