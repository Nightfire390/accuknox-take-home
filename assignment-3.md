# Assignment 3
This assignment requires explaining a complex project I am proud of.

Github: https://github.com/Nightfire390/clanker

## Clanker
This is my most recent undertaking of a project. The concept of the project
is simple. Developers jumped from basic MCP based bots to fully autonomous
agents, while the gap between them leaves users like me stranded. I do not
want to use VM to run an agent and I don't necessarily require fully autonomous
capabilities. What i need is a curated set of capabilities and my own agent
that i define. Hence, comes the harness clanker

Clanker is a bring-your-own-key LLM harness that let's users define their own
agentic loop and tools via luau, a lua based language developed for roblox.
This capability of using luau to define agent allows extreme flexibility and
extensibility for developers, who can make basically any kind of agent with this.
Clanker is opinionated about having users define their own agents. The harness is
an engine that let's users own the workflow completely, such that there are no
surprises in production.

The hard part comes from sandboxing, and isolation layers. The config is completely
isolated from the actual capability. It can define the capabilities that the LLM uses,
but it cannot directly make calls on those capabilities because primitives like io, os,
etc. are excluded from luau sandbox. This means any os calls, spawns and writes are
strictly isolated to tool layer. This prevents unwitting users from accidentally creating
a config that writes on OS, while simultaneously allow powerusers to have tools that can
potentially make the agent autonomous.
