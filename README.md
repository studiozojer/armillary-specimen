# Armillary Specimen

Armillary is a routing system for working with AI agents. It prepares an agent’s [**cognitive lightcone**](https://reading.supply/@pageofswrds/the-cognitive-lightcone-3yEWb8) by choosing the context and perspective it starts with and giving it paths to the knowledge it may need as the work unfolds. The aim is to start a session already oriented to the work and aligned with how we want to approach it.

An **operator** brings a particular perspective, way of working, and set of responsibilities. Tycho brings a reflective lens, an archetype graph, and continuity through a journal. Other operators can bring different readings of the same situation, such as a designer’s eye for how an interaction feels or a provenance lens for tracing how a decision was reached. The model runs the session. The operator’s files give it a starting perspective and a way to find the context it needs.

The **commons** holds project context, working philosophy, shared decisions, and skills that operators can apply to specific work. For example, the daoUI skill draws on the design system’s philosophy and review evidence to guide interface work across projects.

## Walk through the files

1. Start with the [router instructions](AGENTS.md) and [composition manifest](modules.toml). The manifest declares the operators, the commons, and when to read each protocol.
2. Follow `@tycho` into [Tycho’s boot](operators/tycho/AGENTS.md). His [worldview](operators/tycho/worldview.md) gives the session a starting perspective. The [archetype graph](operators/tycho/graphs/archetypes/README.md) and [journal](operators/tycho/journal/README.md) give it places to go when the work needs more context.
3. Open the [commons](commons/README.md). Follow the [daoUI design skill](commons/skills/daoui-design/SKILL.md) into the [design philosophy](commons/projects/daoui/philosophy.md) and a [review from Jera](commons/projects/jera/thread-pull-to-refresh.md) to see how a shared practice connects to a real project.

This repository is a standalone example you can browse on GitHub. The files are drawn from the working Armillary and adapted for this walkthrough.
