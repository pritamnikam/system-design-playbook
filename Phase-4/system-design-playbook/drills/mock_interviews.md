# Mock interview drills
Rules: 45 minutes, whiteboard or paper, speak out loud, then self-score with the rubric below. Redo any design you scored under 3 in two weeks.

## Prompts (easy to hard)
1. URL shortener with analytics and custom aliases
2. API rate limiter for a public API with per-key tiers
3. Notification service (push, email, SMS) with user preferences
4. Chat app with groups, presence and read receipts
5. News feed for 200M daily users, including celebrities
6. Dropbox-style file sync with sharing
7. Video upload and streaming platform
8. Web crawler plus search for 1B pages
9. Ride-hailing dispatch and trip state
10. Payment service that must never double charge
11. Design a distributed job scheduler
12. Design a multi-region key-value store (hard, uses modules 04-06 heavily)

## Self-score (1 to 5 each)
- Requirements: asked about scale, read:write, latency, consistency, out of scope
- Estimates: numbers turned into decisions
- Design: clear APIs and data model, coherent high-level flow
- Depth: one or two components taken to real detail (data structures, failure handling)
- Trade-offs: named alternatives and why you rejected them
- Failure and operations: what breaks, what you monitor, how you roll out
- Communication: structure, pacing, responding to hints
Senior bar: 4+ on Trade-offs, Failure and operations, and Depth.
