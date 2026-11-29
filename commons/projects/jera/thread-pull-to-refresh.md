# Jera’s pull-to-refresh and thread navigation

On November 27, David pulled to refresh a Jera conversation in a preview and saw the Back button, title, and audience label move with the thread. The screen had placed the navigation header inside the same scroll container as the conversation.

The fix gave the conversation its own scroll container. The post, replies, and refresh indicator move during a pull. The navigation header holds its position. In an iPhone simulator, captures before and during a held pull showed the same header pixels. The pull still retried the request and restored the conversation.

The case gives [daoUI](../daoui/README.md) a concrete example to consider for its navigation and scrolling guidance.

*Adapted from daoUI’s November 27 review of Jera’s thread pull-to-refresh.*
