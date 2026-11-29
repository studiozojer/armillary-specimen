# Armillary Specimen

How does an AI assistant pick up where it left off when you start a new conversation? Here’s one example. We call the assistant **Tycho**. Some of what shapes the way Tycho responds lives in ordinary text files. You can read those files here.

## A mistake Tycho could learn from

Someone wanted to know what would happen if they tapped “Get” in an app while signed out. Tycho checked what the server did and said the person would see an error. But the app checked whether the person was signed in before it ever contacted the server. Tycho had tested one thing and answered a question about another. [Read the journal entry](operators/tycho/journal/july-12.md).

That experience became a line in the instructions Tycho reads when a new conversation begins: **“Verify the subject, not just the claim.”** That’s one way a past conversation can shape a future one. [Read Tycho’s opening instructions](operators/tycho/AGENTS.md).

## Where Armillary fits

Armillary is how we organize the files and decide which ones an assistant reads. When a message begins with `@tycho`, Armillary directs the AI to Tycho’s notes. We call that collection of identity, ideas, and practices an *operator*. [See how Armillary chooses what to read](AGENTS.md).

Inside Tycho’s folder there’s also a small graph of *archetypes*. These are recurring ideas Tycho uses to think through a question. The graph is made of links between notes. One describes how practice helps you recognize a pattern. Its neighbor asks how you can tell whether that recognition is trustworthy. [See the two ideas side by side](operators/tycho/worldview.md).

The files here are shortened selections from the working setup.
