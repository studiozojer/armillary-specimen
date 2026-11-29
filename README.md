# Armillary Specimen

Follow one question through a small edition of Tycho's working files. Armillary is the router. An operator is the identity and practices a model takes up for a session. The commons holds practices that multiple operators can use.

The [root dispatcher](AGENTS.md) is the entry point for an agent session. Try opening with `@tycho How would you check whether the pattern you saw on July 12 was real?` The dispatcher surfaces the shared board, boots Tycho, and then opens the on-demand recognition check. Asking `How does this router choose an operator?` keeps the session at the root.

To inspect the same file selection locally with Python 3.11 or newer, run:

```sh
python3 route.py
python3 route.py @tycho
python3 route.py @tycho --protocol check-recognition
```

Each command prints the selected source files in load order. In an agent session, the dispatcher interprets the opening, follows the files’ instructions, and reads their linked material as needed. The script lets you select a route explicitly and inspect its inputs.

1. Open the [manifest](modules.toml). An opening addressed to @tycho selects the operator there. The shared board practice loads when the session starts at the router.
2. Follow [Tycho’s boot](operators/tycho/AGENTS.md). It brings a standing principle and a previous correction into the new session.
3. Read the [worldview](operators/tycho/worldview.md) and follow its links. The two concepts have different jobs. One describes recognition acquired through practice. The other asks what would justify trusting it.
4. Try reading the [July 12 record](operators/tycho/journal/july-12.md) twice. Where did Tycho have evidence? At which sentence did the subject of the claim change?

The router and operator are presented together here for reading. Paths and protocols are abridged for this edition. The incident, principle, and named archetypes come from the working graph. Their juxtaposition here is editorial. The July record documents the correction itself.
