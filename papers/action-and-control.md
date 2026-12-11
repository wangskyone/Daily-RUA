# Action Generation & Control

[Back to Daily RUA](../README.md)

## Reviewed papers

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-09 | [MobileRUA: An Agent Framework for Household Mobile Manipulation](https://arxiv.org/abs/2612.14377) | Mobile manipulation · Goal and motion primitives · Sim | Combines a cross-room map and reachability cues with two layers of primitives for bimanual household tasks. The paper evaluates the agent on BEHAVIOR-1K and RobotAgentBench. |
| 2026-12-08 | [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | Harness optimization · Fixed model weights · Sim-to-real | Uses execution feedback to rewrite instructions and tools, then consolidates successful tool sequences into reusable skills. Its pre- and post-training stages update the harness around the model. |
| 2026-11-30 | [Harness²: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation](https://arxiv.org/abs/2611.41846) | Learned skill primitives · Localizers · Sim-to-real | A coding agent trains stage-specific visuomotor skills and visual localizers in simulation. The VLM deploys these components for fine alignment and contact-rich execution. |
| 2026-11-24 | [PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents](https://arxiv.org/abs/2611.33144) | Code as policy · Skill library · Sim + real | Parallel agents search for task skills. A distillation stage composes candidate skills into an executable program, which is refined under randomized layouts and tested on two real bimanual platforms. |
| 2026-11-11 | [JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009) | Fixed harness · EEF commands · Sim | Isolates effects of episode history, early motion termination, experience reuse, and geometry on the same RoboDojo setup. |
| 2026-11-01 | [Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | Unified tools · EEF, IK/FK & motion planning · Sim + real | Maps common perception and motion calls to simulator and real-robot backends through adapters. Supports open-weight agent execution, further training, and hybrid configurations with a learned policy. [Code](https://github.com/Open-RUA/uni-robot-agent) · [IK/FK interface](https://github.com/Open-RUA/uni-robot-agent/blob/main/docs/integrations.md#coordinated-arm-targets) |
| 2026-10-04 | [RobotUse: Allocating Computation, Context, and Decisions](https://arxiv.org/abs/2610.04929) | Visual target and pose selection · Motion planning · Execution feedback | A VLM selects targets and poses while the backend handles geometry, motion planning, and control. Subagents condense subgoal interactions and a persistent playbook retains experience. [Project](https://robotuse-team.github.io/) |
| 2026-09-21 | [An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond](https://arxiv.org/abs/2609.24170) | EEF commands through a thin harness · RoboProbe L3 | Investigates the model directly specifying EEF motions through an inspection-and-execution interface. RoboProbe distinguishes this action path from high-level model supervision. |
| 2022-09-16 | [Code as Policies: Language Model Programs for Embodied Control](https://arxiv.org/abs/2209.07753) | Code as policy · Primitive APIs · Feedback loops | Uses few-shot language-to-code examples to generate programs that call perception and control primitives, including waypoint and reactive policies. |

For direct model-generated trajectories and EEF poses, see **Unified-RUA** and **PEAR** in [Robot LLM Training](training.md#reviewed-papers).

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches. The date is the first submission date when available or the arXiv announcement date otherwise.

<!-- daily-rua:auto:start -->

| Date | Paper | Tags | Matched signals |
| --- | --- | --- | --- |
| 2026-12-10 | [Agentic Progress Estimation for Robotic Tasks](https://arxiv.org/abs/2612.13848) | Auto · Announced | Skills/tools |
| 2026-12-07 | [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | Auto | Skills/tools |
| 2026-12-06 | [TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models](https://arxiv.org/abs/2612.09653) | Auto | EEF/action |
| 2026-12-04 | [SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860) | Auto | Skills/tools |

<!-- daily-rua:auto:end -->
