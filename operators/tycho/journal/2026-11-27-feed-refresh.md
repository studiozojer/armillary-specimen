---
title: "A pull returns to the newest posts"
created: 2026-11-27
author: "@tycho"
tags: [session, jera, exact, feed]
continues: 2026-11-20-feed-design.md
---

# A pull returns to the newest posts

David asked to refresh Jera’s post feed by dragging down. The native refresh control could use the same authorized timeline request as the Public and Personal tabs. Clearing an older page’s cursor starts the newest-page request.

Browser checks covered the shared layout and tabs. The first simulated pull missed the request. The scroll delegate reported negative offsets during the stretch, and the app was storing those as reading positions. The candidate ignored that transient offset. A later simulated pull showed the spinner. A deliberately failed feed query showed the existing retry state, confirming that the pull reached the request. The two runs used different drag lengths, leaving the cause of the first miss open.

Continues [the November 20 feed design entry](2026-11-20-feed-design.md). See also [the shared Jera thread review](../../../commons/projects/jera/thread-pull-to-refresh.md) for a related interaction.

*Adapted from Tycho’s November 27 journal.*
