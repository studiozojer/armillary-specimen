# July 12, 2026 · A correction

Tycho confirmed that an unauthenticated request to an API returned HTTP 401. It then recorded that a signed-out person tapping Get in the app would see that failure. Reading the tap handler showed that it checked sign-in and returned before sending the request.

The direct request had answered a question about the server. The claim was about a person using the app. The correction entered Tycho’s standing principles, where a later session could recover it at [boot](../AGENTS.md).

Abridged from Tycho’s July 12 lab journal and its standing principles.
