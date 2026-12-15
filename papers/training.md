# Robot LLM Training

[Back to Daily RUA](../README.md) · [Training labels](../README.md#reading-guide)

## Reviewed papers

**WBC focus** · We prioritize training language agents to generate coordinated whole-body targets or invoke a whole-body controller. The interface label describes what the agent outputs. The WBC tag describes what the robot coordinates.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |
| 2026-12-11 | [Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](https://arxiv.org/abs/2612.18627) | Harness-based · Closed-loop SFT · Sim-to-real | Trains Qwen3.8-27B on 6,600 simulated trajectories to write short Python programs with five core primitives. The agent checks execution feedback before continuing or correcting a motion. [Project](https://lento-1.github.io/) |
| 2026-12-10 | [Unified-RUA: Unifying Multimodal Reasoning and Continuous Trajectory Generation in a Robot-Use Agent](https://arxiv.org/abs/2612.16356) | Hybrid · Offline SFT · Control · Efficiency | A 4B model interleaves text/tool use with direct trajectory chunks produced in a single forward pass through the language head. Its first output token gates immediate action versus deliberation. |
| 2026-12-10 | [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172) | Harness-based · Code for EEF and function calls · Distillation + RL | Trains a 27B agent in simulation to express motion and higher-level calls in executable code. Short line annotations preserve reasoning that the code leaves implicit. [Project](https://dagroup-pku.github.io/PyRUA-Lean/coder/) |
| 2026-12-09 | [Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use](https://arxiv.org/abs/2612.15470) | Native EEF/action · RL · Sim | Phycoder generates continuous end-effector waypoints and gripper commands from RGB observations and execution feedback. IK executes each sequence. Training on binary rewards across 40 LIBERO tasks yields 75.0% mean success. |
| 2026-12-03 | [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021) | Harness-based · SFT + online RL · Sim-to-real · Efficiency | Fine-tunes Qwen on concise expert reasoning and tool-call traces, then runs online RL in simulation using a shared 3D perception and control harness. The authors report sub-second tool calls. [Code](https://github.com/roboterax/Fast-RUA) |
| 2026-12-03 | [From Visual Questions to Execution: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training](https://arxiv.org/abs/2612.05163) | Harness-based · EviPilot · Python · SFT + RL | EviPilot learns to combine visual tools in a persistent Python session with supervised examples and verifiable question-answer rewards. It calls navigation and pixel interaction APIs in closed loop. Further RL uses VIGIL’s task score. [Project](https://xpeng-robotics.github.io/EviPilot/) |
| 2026-12-01 | [Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://arxiv.org/abs/2612.02557) | Harness-based · EEF targets via MCP · RL + distillation | The agent specifies end-effector motions and gripper commands through MCP tools. A 27B model learns from simulated task progress. Distillation followed by RL yields a 4B agent with 71.6% success on LIBERO-Spatial. [Interface](https://arxiv.org/html/2612.02557#A2.SS2) |
| 2026-11-30 | [RoMA: VLM as Universal Robot Policy via Environment Scaling](https://arxiv.org/abs/2611.41797) | Native action · Fixed motion vocabulary · SFT + RL | A coding agent builds 5,000 verified simulators for Qwen3.8-27B. The policy computes targets from camera calibration and outputs up to four primitive commands per turn, including Cartesian displacements and wrist rotations. [Interface](https://vlm-as-policy.github.io/RoMA/) |
| 2026-11-24 | [RoboHarness-RL: Agentic Reinforcement Learning for VLM-Based Robot Manipulation](https://arxiv.org/abs/2611.32016) | Harness-based · Grasp and motion tools · SFT + RL | Qwen3.5-9B learns from successful teacher traces, then optimizes tool calls with multi-turn task rewards. LiteHarness executes grasp selections, EEF targets and gripper commands. RL raises RoboTwin 2.0 success from 31.2% to 44.0%. [Project](https://aim-uofa.github.io/RoboHarness-RL/) |
| 2026-11-19 | [EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL](https://arxiv.org/abs/2611.26196) | Harness-based · Python to 7D EEF · SFT + online RL | A 9B agent writes code through one Python execution tool with raw observations and 7D EEF control. Success on 100 held-out LIBERO Spatial states rose from 14 after SFT to 84 after RL. |
| 2026-11-13 | [Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562) | Native EEF/action · Simulation RL · Sim-to-real · Control | PEAR post-trains a reasoning model with robot-use RL. The model predicts the next EEF pose directly and is tested on unseen hardware, tasks, and instructions. |
| 2026-10-29 | [CaPtain: Post-Training Open Robot-Use Agents with a Physics Critic](https://arxiv.org/abs/2610.40799) | Harness-based · Perception and motion primitives · SFT + RL | Trains a 4B VLM on tool interactions. A training-time critic uses simulator state to assign credit to individual requests. The agent reaches 78.5% success on LIBERO-PRO. |
| 2026-10-20 | [AgenticRoboRL: Bringing Coding-Agent Post-Training to Agentic Robotics](https://arxiv.org/abs/2610.28589) | Harness-based · Skill calls and control code · SFT + RL | Adapters connect planner interactions to task outcomes while executors stay fixed. A 9B planner improved from 18.1% to 71.0% success on LIBERO-PRO without external memory. |
| 2026-09-09 | [Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) | Harness-based · Fine-tuning and zero-shot · Data pipeline | The study fine-tunes small VLMs on discrete semantic action units and also evaluates frozen frontier models with the same interface. Its GUMI interface collects observation–action demonstrations from humans and agents. |

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches. The date is the first submission date when available or the arXiv announcement date otherwise.

<!-- daily-rua:auto:start -->

No automatic matches yet.

<!-- daily-rua:auto:end -->
