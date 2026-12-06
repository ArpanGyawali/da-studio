---
name: topic-scout
description: Score survival/disaster story ideas by demand, existing YouTube coverage, timing and the creator's edge, and update the ranked backlog in backlog/topics.csv. Use when choosing the next episode or adding new story ideas.
---

# Topic scout

Goal: a ranked backlog so every episode is a story people already search for and nobody has told well.

## Inputs
- `backlog/topics.csv` (existing rows) and any new seed stories the user names.
- `YOUTUBE_API_KEY` from `.env`.

## Steps
1. For each row with status `backlog` (and any new seeds), make sure `wikipedia_article` is the exact English Wikipedia title. Add new rows for new seeds.
2. Run `python scripts/topic_scout.py`. If it doesn't exist, create it first:
   - Wikipedia demand: GET `https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{article}/monthly/{start}/{end}` for the last 12 months (send a descriptive User-Agent). Store the monthly average.
   - YouTube coverage: YouTube Data API v3 `search.list` (q = story name + "documentary", type=video, maxResults=10, relevanceLanguage=en), then `videos.list` for statistics and `channels.list` for subscriber counts. Record top-5 view counts, the age of the top video, and an "outlier" flag when a video's views exceed 3x its channel's subscribers.
   - Respect quota: search.list costs 100 units and is capped at 100 calls/day; cache results in `data/cache/` and skip rows scanned in the last 30 days.
3. Score each story 1–5 on: demand (pageviews), gap (top video old, low quality or from a small channel), timing (anniversary or news peg in the next 60 days), edge (Kathmandu footage, data to chart, strong lens angle). Edge is a judgement call; explain it in `notes`.
4. Write the total to `score`, sort by score, and save `backlog/topics.csv`.
5. Reply with the top 5, one line each: why it scores, the best existing video to beat, and the outlier titles worth learning from.

## Rules
- Never copy titles from other channels verbatim; learn the pattern.
- Himalaya first, but a story with a strong outlier signal elsewhere (aviation, sea, jungle, cold) may outrank it (4 Dec 2026).
- Also run the YouTube search with relevanceLanguage=hi and a Hindi query; record Hindi outliers (the Hindi aviation niche is proven: REVEALING EYES, 6M subs).

## Timing and current events (creator, 5 Nov 2026)
- Before ranking, research what is in the news now and over the next 60 days (fresh disasters, rescues, investigation reports, film/series releases, round anniversaries), and pull the last 3–6 months of Wikipedia pageviews for each candidate: a rising curve beats a high flat one.
- Verify every news peg against the original article before it changes the ranking.
- Score "story strength" too: one real protagonist, a clear decision, a twist; a topic with demand but no decision is not an episode.
