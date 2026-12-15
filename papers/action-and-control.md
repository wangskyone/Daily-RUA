# Whole-Body Control & Action Generation

[Back to Daily RUA](../README.md)

## Reviewed papers

We prioritize **whole-body control (WBC)** for robot-use agents. How does the agent coordinate the legs or mobile base, torso and arms while reaching, balancing or maintaining contact?

The **WBC** tag identifies papers where the agent generates coordinated whole-body motion or calls a whole-body controller. Notes describe what the agent commands, what the controller solves and how feedback changes the next action. **Mobile manipulation** also covers systems that move and reach in separate stages. The archive retains earlier work on tabletop control and action interfaces.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-10 | [From My Robot to Yours: Turning Local Experience into Transferable Robot Skills](https://arxiv.org/abs/2612.17072) | OpenSauce · Skills · Platform-specific MCP tools | A coding agent distills reusable task skills. Another agent adapts them through the target robot’s MCP interface across eight simulation platforms and two real embodiments. [Project](https://robot-opensauce.github.io/) |
| 2026-12-10 | [Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video](https://arxiv.org/abs/2612.16265) | WBC · Whole-body references · Sim | An LLM writes a whole-body reference for a Go2 half-turn jump and fits a dynamics model using rollout feedback. PPO learns to coordinate trunk rotation and leg contacts. Scoring checks airborne rotation, landing and stability. |
| 2026-12-09 | [MobileRUA: An Agent Framework for Household Mobile Manipulation](https://arxiv.org/abs/2612.14377) | Mobile manipulation · Base and torso positioning · Sim | The agent uses arm reachability masks computed from forward kinematics to reposition the base or adjust torso height before reaching. It can revise contact points or command incremental EEF motions after observing an obstruction. |
| 2026-12-09 | [Dataset as Policy: Generalizing Dexterity through Agentic Composition](https://arxiv.org/abs/2612.14378) | Contact primitives · Code generation · Real hands | A coding agent composes a graph of contact segments from 300 hours of teleoperation, fits motions using stereo vision and touch, and programs missing transitions. [Project](https://jingliangli.com/DaP/) |
| 2026-12-08 | [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | Harness optimization · Fixed model weights · Sim-to-real | Uses execution feedback to rewrite instructions and tools, then consolidates successful tool sequences into reusable skills. Its pre- and post-training stages update the harness around the model. |
| 2026-12-08 | [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) | ROS 2 · Python · Code as policy or skill | A persistent runtime coordinates device primitives. The agent can compile a task into a standalone program or retain reusable skills that it invokes during future episodes. |
| 2026-12-07 | [R²SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents](https://arxiv.org/abs/2612.11024) | Python tools · Execution feedback · Skill revision | A second agent reviews episodes, edits shared tools and recovery instructions, and validates revisions on development tasks. The acting agent computes tool arguments from current observations. |
| 2026-12-07 | [CARIO: Coding Agents for Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2612.10357) | Mobile manipulation · Dual-arm and torso QP · Python | On BEHAVIOR-1K the agent commands base velocity separately from a quadratic program that tracks hand poses using both arms and the torso. Wrist images reveal missed grasps and guide posture adjustments before a retry. |
| 2026-12-07 | [Rehearse, Then Act: Safe, Constrained Long-Horizon Manipulation with a Digital Twin](https://arxiv.org/abs/2612.12095) | Digital twin · Python · Skill sequencing | A VLM writes Python programs that call grasp and placement skills. A digital twin tests whether later actions remain feasible and on time. Execution feedback lets the VLM write recovery programs from the reached state. |
| 2026-12-04 | [Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work](https://arxiv.org/abs/2612.06958) | RoboDojo · Executable task programs · EEP | In the RoboDojo experiments, a coding agent combines perception, manipulation, progress checks and recovery in task programs. It revises failed decisions and replays candidate programs under matched conditions. [RoboDojo protocol](https://arxiv.org/html/2612.06958) |
| 2026-12-02 | [Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330) | StageCraft · Bimanual trajectories · 3D reconstruction | StageCraft rehearses 14-DoF bimanual motions in a reconstructed PhysX scene. The agent revises the motion or scene after failed trials, then executes a checked trajectory and updates its reconstruction from new observations. [Code](https://github.com/yy-yi/StageCraft) |
| 2026-11-30 | [Harness²: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation](https://arxiv.org/abs/2611.41846) | Learned skill primitives · Localizers · Sim-to-real | A coding agent trains stage-specific visuomotor skills and visual localizers in simulation. The VLM deploys these components for fine alignment and contact-rich execution. |
| 2026-11-24 | [PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents](https://arxiv.org/abs/2611.33144) | Code as policy · Skill library · Sim + real | Parallel agents search for task skills. A distillation stage composes candidate skills into an executable program, which is refined under randomized layouts and tested on two real bimanual platforms. |
| 2026-11-11 | [JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009) | Fixed harness · EEF commands · Sim | Isolates effects of episode history, early motion termination, experience reuse, and geometry on the same RoboDojo setup. |
| 2026-11-01 | [Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | Unified tools · EEF, IK/FK & motion planning · Sim + real | Maps common perception and motion calls to simulator and real-robot backends through adapters. Supports open-weight agent execution, further training, and hybrid configurations with a learned policy. [Code](https://github.com/Open-RUA/uni-robot-agent) · [IK/FK interface](https://github.com/Open-RUA/uni-robot-agent/blob/main/docs/integrations.md#coordinated-arm-targets) |
| 2026-10-04 | [RobotUse: Allocating Computation, Context, and Decisions](https://arxiv.org/abs/2610.04929) | Visual target and pose selection · Motion planning · Execution feedback | A VLM selects targets and poses while the backend handles geometry, motion planning, and control. Subagents condense subgoal interactions and a persistent playbook retains experience. [Project](https://robotuse-team.github.io/) |
| 2026-09-21 | [An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond](https://arxiv.org/abs/2609.24170) | EEF commands through a thin harness · RoboProbe L3 | Investigates the model directly specifying EEF motions through an inspection-and-execution interface. RoboProbe distinguishes this action path from high-level model supervision. |
| 2026-09-21 | [MimicAgent: Quadruped Skills via Prompt-to-Trajectory Generation](https://arxiv.org/abs/2609.24145) | WBC · Code-generated trajectories · Sim-to-real | A coding agent generates and revises base and foot trajectories using kinematic checks. A 50 Hz tracking policy coordinates 12 leg joints and four wheels on Go2-W. The authors test five skills on hardware. [Project](https://luckykantnayak.github.io/mimic-agent/) |
| 2022-09-16 | [Code as Policies: Language Model Programs for Embodied Control](https://arxiv.org/abs/2209.07753) | Code as policy · Primitive APIs · Feedback loops | Uses few-shot language-to-code examples to generate programs that call perception and control primitives, including waypoint and reactive policies. |

For direct model-generated trajectories and EEF poses, see **Unified-RUA** and **PEAR** in [Robot LLM Training](training.md#reviewed-papers).

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches. The date is the first submission date when available or the arXiv announcement date otherwise.

<!-- daily-rua:auto:start -->

| Date | Paper | Tags | Matched signals |
| --- | --- | --- | --- |
| 2026-12-07 | [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | Auto | Skills/tools |
| 2026-12-04 | [SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860) | Auto | Skills/tools |

<!-- daily-rua:auto:end -->

## Related references

Execution monitoring can inform an agent's next action. This section covers diagnostic methods that do not themselves generate robot commands.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-08 | [Agentic Progress Estimation for Robotic Tasks](https://arxiv.org/abs/2612.13848) | Progress estimation · Failure diagnosis | APE tracks gripper motion, object state and contact to identify when a failure occurred, what went wrong and where execution can resume. |
