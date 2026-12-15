# Code World Model

[Back to Daily RUA](../README.md) · [Memory](#memory) · [RUA](#rua) · [Reviewed papers](#reviewed-papers)

This track covers work where executable code represents a scene, maintains world state or predicts how an action changes the environment. A model can also use a neural renderer to turn that state into observations.

## Memory

How does the model remember a place or object after it leaves view? We look for how observations update persistent state, how the model retrieves it on a revisit, and how the authors test consistency when the scene changes.

## RUA

How does a robot-use agent query or run the model before acting?

- **Navigation** · The agent can use a scene program to check reachability, compare routes or replan after a new observation.
- **Loco-Manipulation** · The agent can simulate how moving the base changes reach, clearance or object interactions during a mobile manipulation task.

The review identifies what the code models, how the agent uses its predictions, and whether the authors tested the result in simulation or on hardware. Generating action scripts alone is outside this track.

## Reviewed papers

Each paper appears once. Tags identify the applicable focus areas.

| Date | Paper | Tags | Contribution |
| --- | --- | --- | --- |

## Automatically collected papers

**Auto** rows are provisional title-and-abstract matches.

<!-- daily-rua:auto:start -->

No automatic matches yet.

<!-- daily-rua:auto:end -->
