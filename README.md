<h1 align="center">Daily RUA</h1>

<p align="center">
  <strong>Robot-Use Agents · Training · Data · Control · Efficiency</strong><br>
  A paper index for language and reasoning models that operate robots in closed loop.
</p>

<p align="center">
  <a href="#paper-index">Browse papers</a> · <a href="#daily-updates">Daily updates</a> ·
  <a href="https://github.com/wangskyone/awesome-VLA-WAM">Awesome VLA–WAM</a>
</p>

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

The [GitHub Actions workflow](https://github.com/wangskyone/Daily-RUA/actions/workflows/daily-papers.yml) checks arXiv daily at **09:17 Asia/Shanghai**. It uses the latest robotics, AI, and computer vision announcements plus a seven-day arXiv search to catch recent papers. New records are deduplicated by version-independent arXiv ID and listed in one primary archive with cross-topic tags. Automatically added rows are marked **Auto** and use title and abstract signals.

Each archive includes an initial set of paper-level notes under **Reviewed papers**. To contribute a paper, open an issue or pull request with the paper link, its main contribution, and evidence for its training interface, setup, or timing metric where applicable.

For broader coverage of agentic robotics, world action models, VLA correction, and efficient VLA, see [Awesome VLA–WAM](https://github.com/wangskyone/awesome-VLA-WAM).
