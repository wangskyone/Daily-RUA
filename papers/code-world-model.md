# Memory & Code World Models

[Back to Daily RUA](../README.md) · [Memory](#memory) · [RUA](#rua) · [Reviewed papers](#reviewed-papers)

This track follows two questions. How do agents and multimodal models preserve and reuse experience? How do robots use executable models of the world to plan their actions?

## Memory

Memory papers can come from any application domain. They can study the model itself or the organization of external memory, even without training, robots or a world model.

- **LLM Agent** · How does an agent write, retrieve, consolidate, correct or forget episodic, semantic and procedural memories across sessions or tasks?
- **Native MLLM** · How does a multimodal model update and read internal memory tokens, slots or recurrent states as new observations arrive? We distinguish these mechanisms from retrieval over an external store.
- **Code Memory** · How do agents organize experience as programs, files, directories, indexes, graphs, databases or reusable skills? This includes how coding agents preserve project context, decisions and solutions across changes to a repository.
- **World Memory** · How does a code world model update persistent scene state and remember objects across viewpoints, occlusions and revisits?

For each paper, we look for what is stored, where it lives, how it is updated and reused, and how the authors evaluate it. GPU memory savings, longer context windows, routine retrieval and code generation alone fall outside this scope.

## RUA

Here we look for a robot-use agent that queries or runs a code world model before acting. Executable code represents a scene or predicts how an action changes the environment.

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
