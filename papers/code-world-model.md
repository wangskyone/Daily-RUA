# Memory & Code World Models

[Back to Daily RUA](../README.md) · [Memory](#memory) · [RUA](#rua) · [Reviewed papers](#reviewed-papers)

How do language agents remember where things are? How do multimodal models retain observations? How do robots use executable models of the world to plan their actions?

## Memory

**LLM Agent** and **Code Memory** papers must study memory of physical or simulated space. We prioritize work that represents, queries or updates this memory through code. Other spatial representations also qualify. A full simulator or a physical robot is optional.

- **LLM Agent** · How does an agent remember object locations, spatial relationships, room layouts or route connectivity across observations? How does it revise that knowledge when an object moves or a route closes?
- **Native MLLM** · How does a multimodal model update and read internal memory tokens, slots or recurrent states as new observations arrive? We distinguish these mechanisms from retrieval over an external store.
- **Code Memory** · How does a scene program, queryable scene graph, spatial database or map API let an agent maintain spatial state? For example, an agent might update a cup’s location after moving it and later query which objects remain on the shelf.
- **World Memory** · How does a code world model update persistent scene state and remember objects across viewpoints, occlusions and revisits?

For spatial memory, we look for a concrete example of what the agent stores and reuses, how the authors evaluate it, and what role code plays. A navigation task or a public code release alone is insufficient. General conversation histories, software repository notes and generic skill libraries fall outside this scope.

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
