---
layout: post
title: "Batch or Streaming? How I’d Design the Data Pipeline Behind Recommendations"
date: 2026-11-12
categories: data-engineering
tags: ['streaming', 'design-systems', 'data-engineering', 'machine-learning', 'recommendation-system']
canonical_url: "https://medium.com/beyond-localhost/batch-or-streaming-how-id-design-the-data-pipeline-behind-recommendations-9792d5bfe0f0?source=rss-46e741355efa------2"
original_url: "https://medium.com/beyond-localhost/batch-or-streaming-how-id-design-the-data-pipeline-behind-recommendations-9792d5bfe0f0?source=rss-46e741355efa------2"
---

Member-only story

# Batch or Streaming? How I’d Design the Data Pipeline Behind Recommendations

*Not every recommendation feature needs real-time processing. The hard part is deciding which ones do.*

Imagine you’re designing recommendations for an ecommerce homepage. A customer opens the page, and the recommendation API has roughly 100 milliseconds to return its response.

That budget has to cover several things: retrieving customer and product features, finding relevant products, ranking those products, running the model, and building the response. The exact budget depends on the application, but let’s use 100 ms as our design target.

Now consider a feature like average order value. To calculate it accurately, you’d need to read the customer’s order history and aggregate months of transactions. Doing that every time someone opens the homepage isn’t going to work. The database query alone could consume a large part of the latency budget, before the recommendation model even gets involved.

This changes how I’d approach the design. Instead of calculating expensive features when a recommendation request arrives, I’d calculate them ahead of time and make them available through a low-latency serving layer.

But not every feature should be calculated in the same way. A customer’s purchase history changes slowly. Their browsing activity can change every few seconds. Treating both the same way creates either unnecessary infrastructure cost or…

---

*Originally published on [Medium](https://medium.com/beyond-localhost/batch-or-streaming-how-id-design-the-data-pipeline-behind-recommendations-9792d5bfe0f0?source=rss-46e741355efa------2).*
