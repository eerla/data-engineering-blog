---
layout: post
title: "I Bombed the Spotify SQL Interview"
date: 2026-05-24
categories: data-engineering
tags: []
series: \"Career Growth"
canonical_url: "https://medium.com/@think-data/i-bombed-the-spotify-sql-interview-78fb09ffebea"
original_url: "https://medium.com/@think-data/i-bombed-the-spotify-sql-interview-78fb09ffebea"
---

### I Bombed the Spotify SQL Interview

#### I went into the Spotify SQL interview feeling pretty confident. But that confidence was broken in 14 minutes into the interview.

I’ve been working as a data engineer for years. I’ve built pipelines, optimized warehouse queries, worked with large-scale event data, and honestly thought SQL would be one of the easier parts of the interview process. What surprised me was that the interview wasn’t really about SQL syntax.

Most of the questions started simple, but quickly turned into discussions around:

- product thinking
- event modeling
- edge cases
- data quality
- metric correctness

Looking back, I realized I prepared for “advanced SQL questions,” but they were evaluating how I think about data systems.

Here are a few questions that caught me off guard.

### Question 1 — “How Would You Calculate DAU?”

The interviewer shared a table like this:

```
song_streams
-------------
user_id
song_id
artist_id
stream_ts
ms_played
device_type
country
```
Then asked, *“How would you calculate Daily Active Users?”*

I immediately wrote something like:

```
SELECT
  DATE(stream_ts) AS dt,
  COUNT(DISTINCT user_id) AS dau
FROM song_streams
GROUP BY 1;
```
Technically correct.

But then the interviewer started asking follow-up questions:

- What qualifies as “active”?
- If a song autoplays for 2 seconds, does that count?
- What about duplicate retry events?
- What about bot traffic?
- Should podcasts count?
- What if offline events sync later?

That’s when I realized they cared less about the query and more about how I define engagement.

I ended up revising the logic to include:

- minimum listening duration
- deduplication assumptions
- filtering noisy events

Something closer to:

```
WITH cleaned AS (
  SELECT DISTINCT
    user_id,
    song_id,
    DATE(stream_ts) AS dt
  FROM song_streams
  WHERE ms_played >= 30000
)
SELECT
  dt,
  COUNT(DISTINCT user_id)
FROM cleaned
GROUP BY dt;
```
The biggest lesson from that question:

before writing SQL, define the behavior correctly.

---

*Originally published on [Medium](https://medium.com/@think-data/i-bombed-the-spotify-sql-interview-78fb09ffebea).*
