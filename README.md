<a id="top"></a>

<h1 align="center">Daily RUA</h1>

<p align="center">
  <strong>Robot-Use Agents · Training · Benchmarks · Control · Efficiency</strong><br>
  A curated reading list on how language agents observe, act and learn on robots.
</p>

<p align="center">
  <a href="#daily-updates"><img src="https://img.shields.io/badge/Review-Daily-0A7F5A?style=flat-square&amp;labelColor=253449" alt="Daily review"></a>
  <a href="#paper-index"><img src="https://img.shields.io/badge/Research%20tracks-4-7D5CC6?style=flat-square&amp;labelColor=253449" alt="Four research tracks"></a>
  <a href="#latest-papers"><img src="https://img.shields.io/badge/Latest%20papers-Up%20to%2010%20each-3F88D6?style=flat-square&amp;labelColor=253449" alt="Up to 10 papers per track"></a>
</p>

<p align="center">
  <a href="#latest-papers">Latest papers</a> &nbsp; · &nbsp;
  <a href="#paper-index">Full archives</a> &nbsp; · &nbsp;
  <a href="#reading-guide">Reading guide</a> &nbsp; · &nbsp;
  <a href="https://github.com/wangskyone/awesome-VLA-WAM">Awesome VLA–WAM ↗</a>
</p>

<p align="center">
  <img src="assets/daily-rua.svg" width="880" alt="A robot arm turns a program into a pick-and-place action and checks its path.">
</p>

## Paper index

All four tracks prioritize **whole-body control (WBC)**. The `WBC` label marks papers that train, evaluate, control or improve the efficiency of agents coordinating multiple parts of the robot.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="#training"><img src="assets/icons/training.svg" width="44" height="44" alt="Latest training papers"></a>
      <h3>01 · Robot LLM Training</h3>
      <p>Training agents to call controllers or generate EEF and whole-body actions.</p>
      <a href="#training"><strong>Latest papers →</strong></a> &nbsp; · &nbsp; <a href="papers/training.md">Full archive</a>
    </td>
    <td width="50%" valign="top">
      <a href="#benchmarks"><img src="assets/icons/benchmarks.svg" width="44" height="44" alt="Latest benchmarks papers"></a>
      <h3>02 · Benchmarks</h3>
      <p>New tasks and scoring protocols for robot use, including manipulation while walking.</p>
      <a href="#benchmarks"><strong>Latest papers →</strong></a> &nbsp; · &nbsp; <a href="papers/benchmarks-and-data.md">Full archive</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="#control"><img src="assets/icons/control.svg" width="44" height="44" alt="Latest control papers"></a>
      <h3>03 · Whole-Body Control &amp; Action Generation</h3>
      <p>Agents coordinating legs or a mobile base with the torso and arms.</p>
      <a href="#control"><strong>Latest papers →</strong></a> &nbsp; · &nbsp; <a href="papers/action-and-control.md">Full archive</a>
    </td>
    <td width="50%" valign="top">
      <a href="#efficiency"><img src="assets/icons/efficiency.svg" width="44" height="44" alt="Latest efficiency papers"></a>
      <h3>04 · Efficiency &amp; Latency</h3>
      <p>Agent latency, controller scheduling and end-to-end task time.</p>
      <a href="#efficiency"><strong>Latest papers →</strong></a> &nbsp; · &nbsp; <a href="papers/efficiency.md">Full archive</a>
    </td>
  </tr>
</table>

## Latest papers

Up to **10 papers per track**, newest first. Open a full archive for contributions, experiments and earlier papers.

<!-- daily-rua:latest:start -->

<a id="training"></a>

### 01 · Robot LLM Training

| Date | Paper | Interface | Links |
| :--- | :--- | :--- | :--- |
| 2026-12-11 | **Lento 1.0**: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces | Harness-based | [arXiv](https://arxiv.org/abs/2612.18627) · [Project](https://lento-1.github.io/) |
| 2026-12-10 | **PyRUA-Coder 1.0**: Towards a Real-Time Open-World Robot-Use Agent | Harness-based | [arXiv](https://arxiv.org/abs/2612.17172) · [Project](https://dagroup-pku.github.io/PyRUA-Lean/coder/) |
| 2026-12-10 | **Unified-RUA**: Unifying Multimodal Reasoning and Continuous Trajectory Generation in a Robot-Use Agent | Hybrid | [arXiv](https://arxiv.org/abs/2612.16356) |
| 2026-12-09 | **Phycoder**: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use | Native EEF/action | [arXiv](https://arxiv.org/abs/2612.15470) |
| 2026-12-03 | **Fast-RUA**: Post-Training a Real-Time Robot-Use Agent | Harness-based | [arXiv](https://arxiv.org/abs/2612.06021) · [Code](https://github.com/roboterax/Fast-RUA) |
| 2026-12-03 | **From Visual Questions to Execution**: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training | Harness-based | [arXiv](https://arxiv.org/abs/2612.05163) · [Project](https://xpeng-robotics.github.io/EviPilot/) |
| 2026-12-01 | **Neso**: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning | Harness-based | [arXiv](https://arxiv.org/abs/2612.02557) · [Interface](https://arxiv.org/html/2612.02557#A2.SS2) |
| 2026-11-30 | **RoMA**: VLM as Universal Robot Policy via Environment Scaling | Native action | [arXiv](https://arxiv.org/abs/2611.41797) · [Interface](https://vlm-as-policy.github.io/RoMA/) |
| 2026-11-24 | **RoboHarness-RL**: Agentic Reinforcement Learning for VLM-Based Robot Manipulation | Harness-based | [arXiv](https://arxiv.org/abs/2611.32016) · [Project](https://aim-uofa.github.io/RoboHarness-RL/) |
| 2026-11-19 | **EmbodyAgent**: Post-Training Embodied VLM Agents via Distillation, SFT, and RL | Harness-based | [arXiv](https://arxiv.org/abs/2611.26196) |

[Full archive →](papers/training.md) &nbsp; · &nbsp; [Back to top ↑](#top)

<a id="benchmarks"></a>

### 02 · Benchmarks

| Date | Paper | Links |
| :--- | :--- | :--- |
| 2026-12-09 | **RobotArena∞ 360**: Open-World Robot Evaluation with Simulation-Native Agentic Scoring | [arXiv](https://arxiv.org/abs/2612.15479) |
| 2026-12-09 | **Robot Daily Exam**: Benchmarking Self-Improving Robot-Use Agents in Daily Work | [arXiv](https://arxiv.org/abs/2612.15352) |
| 2026-12-09 | **RoboExam**: A Shared-Task Benchmark for Robotic Components and Systems | [arXiv](https://arxiv.org/abs/2612.15228) |
| 2026-12-08 | **CaP-Safe**: Benchmarking Adversarial Robustness of Agent-Generated Robot Programs | [arXiv](https://arxiv.org/abs/2612.13899) |
| 2026-12-07 | **RoboDeliberator**: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks | [arXiv](https://arxiv.org/abs/2612.10561) |
| 2026-12-07 | **e2RUA**: Evaluating and Evolving Vision-Language Robot-Use Agents | [arXiv](https://arxiv.org/abs/2612.10501) |
| 2026-12-06 | **RoboShadow**: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench | [arXiv](https://arxiv.org/abs/2612.09980) |
| 2026-12-05 | **RoboMetriX**: Benchmarking Metric-Constrained Manipulation for Vision-Language Models | [arXiv](https://arxiv.org/abs/2612.08560) |
| 2026-12-02 | **EmbodiVerse**: Benchmarking General Physical Intelligence for Open-World Embodiments `WBC` | [arXiv](https://arxiv.org/abs/2612.04362) |
| 2026-12-02 | **A Pilot of Robots’ Last Exam** | [arXiv](https://arxiv.org/abs/2612.04318) |

[Full archive →](papers/benchmarks-and-data.md) &nbsp; · &nbsp; [Back to top ↑](#top)

<a id="control"></a>

### 03 · Whole-Body Control & Action Generation

| Date | Paper | Links |
| :--- | :--- | :--- |
| 2026-12-10 | **From My Robot to Yours**: Turning Local Experience into Transferable Robot Skills | [arXiv](https://arxiv.org/abs/2612.17072) · [Project](https://robot-opensauce.github.io/) |
| 2026-12-10 | **Equations, Not Networks**: LLM-Written Robot Models for Data-Efficient Control from One Video `WBC` | [arXiv](https://arxiv.org/abs/2612.16265) |
| 2026-12-09 | **Dataset as Policy**: Generalizing Dexterity through Agentic Composition | [arXiv](https://arxiv.org/abs/2612.14378) · [Project](https://jingliangli.com/DaP/) |
| 2026-12-09 | **MobileRUA**: An Agent Framework for Household Mobile Manipulation | [arXiv](https://arxiv.org/abs/2612.14377) |
| 2026-12-08 | **Robota-RSI**: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents | [arXiv](https://arxiv.org/abs/2612.13193) |
| 2026-12-08 | **Kinex**: One Self-Improving Agent for Every Robot | [arXiv](https://arxiv.org/abs/2612.12448) |
| 2026-12-07 | **Rehearse, Then Act**: Safe, Constrained Long-Horizon Manipulation with a Digital Twin | [arXiv](https://arxiv.org/abs/2612.12095) |
| 2026-12-07 | **R²SI**: Recursive Robot Self-Improvement for Generalizable Embodied Agents | [arXiv](https://arxiv.org/abs/2612.11024) |
| 2026-12-07 | **ToaSt**: Touch as a State for Agentic Robot Manipulation `Auto` | [arXiv](https://arxiv.org/abs/2612.10533) |
| 2026-12-07 | **CARIO**: Coding Agents for Long-Horizon Mobile Manipulation | [arXiv](https://arxiv.org/abs/2612.10357) |

[Full archive →](papers/action-and-control.md) &nbsp; · &nbsp; [Back to top ↑](#top)

<a id="efficiency"></a>

### 04 · Efficiency & Latency

| Date | Paper | Links |
| :--- | :--- | :--- |
| 2026-12-09 | **RoboLive**: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding | [arXiv](https://arxiv.org/abs/2612.15093) |
| 2026-12-09 | **SpecRUA**: Speculative Robot-Use Agents | [arXiv](https://arxiv.org/abs/2612.14929) |
| 2026-12-08 | **FlashRUA**: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues and Quick Preemption | [arXiv](https://arxiv.org/abs/2612.13580) |
| 2026-12-07 | **RUAcc-3D**: Toward Practical Robot-Use Agents via Chip and Harness Co-Design | [arXiv](https://arxiv.org/abs/2612.11103) |
| 2026-12-06 | **EVA**: Geometry-Grounded Sparse Planning for Robotic Manipulation | [arXiv](https://arxiv.org/abs/2612.09399) |
| 2026-12-03 | **Lower Cost, Better Actions**: ManipISA for Open-Weight Robot Agents | [arXiv](https://arxiv.org/abs/2612.05002) · [Code](https://github.com/Harbara-Ai/ManipISA) |
| 2026-12-02 | **ReSOAR**: Towards Responsive and Self-organizing Agentic Robot Systems | [arXiv](https://arxiv.org/abs/2612.02952) |
| 2026-11-25 | **SOLVE**: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator | [arXiv](https://arxiv.org/abs/2611.34750) · [Project](https://serenos.github.io/solve-website/) |
| 2026-11-23 | **ACAP**: Asynchronous Coding Agents for Efficient Robot Control | [arXiv](https://arxiv.org/abs/2611.31205) |

[Full archive →](papers/efficiency.md) &nbsp; · &nbsp; [Back to top ↑](#top)

<!-- daily-rua:latest:end -->

## Reading guide

<details>
<summary><strong>Training interfaces, dates and review status</strong></summary>

- **Harness-based** training adapts the agent model to an external tool or primitive interface. A call to a predefined `move_eef` tool can carry coordinates and still belongs to this category.
- **Native EEF/action** training makes EEF (end-effector) poses, joint actions, or trajectories the model's direct output. A low-level controller or IK solver may still execute those outputs.
- **Hybrid** training supports both direct action generation and external tool or skill use. **Training unclear** flags cases where the abstract gives too little detail. The index also identifies work that trains a separate controller, skill, or localizer, or optimizes a harness around fixed model weights.
- Dates follow the first arXiv submission, public report or, if needed, the announcement. **Auto** marks provisional matches based on titles and abstracts.

</details>

**Related references** &nbsp; · &nbsp; [Data pipelines](papers/benchmarks-and-data.md#related-references) &nbsp; · &nbsp; [Execution diagnostics](papers/action-and-control.md#related-references) &nbsp; · &nbsp; [Policy comparisons](papers/efficiency.md#related-references)

## Daily updates

The maintainer reviews a daily shortlist and selects papers for the archives. To suggest a paper, open an issue or pull request with its link, main contribution and evidence for the relevant interface, benchmark or timing result.

<details>
<summary><strong>Refresh the paper tables</strong></summary>

Run `python3 scripts/collect_papers.py --refresh-readme` after editing the archives. [GitHub Actions](https://github.com/wangskyone/Daily-RUA/actions/workflows/daily-papers.yml) checks that the homepage matches them.

</details>

---

<p align="center">
  <strong>📚 <a href="https://github.com/wangskyone/awesome-VLA-WAM">Explore Awesome VLA–WAM →</a></strong><br>
  Agentic robotics · World action models · VLA correction · Efficient VLA
</p>
