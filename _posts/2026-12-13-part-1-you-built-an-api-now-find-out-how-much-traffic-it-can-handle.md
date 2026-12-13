---
layout: post
title: "Part 1: You Built an API. Now Find Out How Much Traffic It Can Handle"
date: 2026-12-13
categories: data-engineering
tags: [api, performance-testing, k6, load-testing, backend, system-design]
series: \"System Design"
canonical_url: ""
original_url: ""
---

Your endpoints work, your functional tests pass, and everything looks good in Postman. But what happens when multiple users start calling your API at the same time?

You've built an API.

The endpoints are ready. Authentication works. Requests return the expected responses. You've tested everything using Postman, fixed the bugs, and your functional tests are passing.

So, is the API ready for production? Not necessarily.

There's one important question you probably haven't answered yet:

**How does your API behave when multiple requests start arriving at the same time?**

A request that takes 100 milliseconds when tested individually might take 500 milliseconds when 50 requests arrive simultaneously. Under heavier traffic, you might start seeing timeouts, connection errors, or server failures.

The API works. But you don't yet know how it behaves under load.

This is where performance testing comes in.

I think one of the first things we should do after building an API is establish its performance baseline. Before trying to find its breaking point or determining how many users it can support, we need to understand how it behaves under a controlled workload.

Let's walk through how I'd approach this.

## 1. Start With a Single API Request

Before simulating hundreds of users, start with one request.

Imagine we've built a simple API:

```
GET /api/products
GET /api/products/{id}
POST /api/orders
GET /api/orders/{id}
```

Let's focus on:

```
GET /api/products
```

The first thing I'd measure is how long this endpoint takes to respond.

You can use Postman, curl, or a browser-based API client. For a quick command-line check:

```bash
curl -s -o /dev/null \
  -w "HTTP Status: %{http_code}\nTotal Time: %{time_total}s\n" \
  https://api.example.com/api/products
```

This gives us two useful pieces of information:

- **HTTP status code**: Did the request succeed?
- **Total time**: How long did the request take?

Suppose the result is:

```
HTTP Status: 200
Total Time: 0.125s
```

Our API responded successfully in approximately 125 milliseconds.

That's a good starting observation. But don't conclude that the API is fast based on one request.

A single request tells us very little about how the API behaves over time. Network conditions, database activity, caching, and server initialization can all influence the result.

I'd send several requests and observe whether the response time is consistent.

For example:

| Request | Response Time |
|---------|---------------|
| 1       | 125 ms        |
| 2       | 118 ms        |
| 3       | 132 ms        |
| 4       | 121 ms        |
| 5       | 127 ms        |

These numbers are illustrative.

We now have a rough idea of how the endpoint behaves when called individually.

But there's a limitation: we're still sending one request at a time.

Real applications don't necessarily work that way.

## 2. What Happens When Requests Start Coming Simultaneously?

Let's introduce a little concurrency.

Imagine a user opens your application. The frontend makes five API calls to load the dashboard.

Another user opens the same application and makes five more calls.

Then another 20 users do the same thing.

Your API is no longer handling one request at a time. Multiple requests are being processed simultaneously.

This is where concurrency becomes important.

For our first experiment, let's send 10 requests simultaneously. Then increase that to 20, 50, and 100.

What should we observe?

- Does response time increase?
- Do all requests return successfully?
- Do some requests time out?
- Does throughput increase?
- Does the API start returning errors?

One important distinction: sending 100 requests simultaneously is not the same as sending 100 requests per second.

Concurrency measures requests in flight at a particular time. Requests per second measures the rate at which requests are sent or completed.

We'll explore that relationship in a later article.

For now, let's focus on what happens when we increase the number of concurrent requests.

## 3. Let's Use k6 to Run Our First Performance Test

There are several tools available for performance testing, including Apache JMeter, Locust, and k6.

For this example, I'll use Grafana k6.

One reason I like k6 is that we can define performance tests using JavaScript, run them from the command line, and inspect the results without needing to build a complicated test plan.

### Install k6

Follow the installation instructions for your operating system:

https://grafana.com/docs/k6/latest/set-up/install-k6/

Once installed, verify it:

```bash
k6 version
```

### Create a basic test

Create a file named `api-baseline.js`.

```javascript
import http from 'k6/http';
import { check } from 'k6';

export const options = {
  vus: 1,
  duration: '30s',
};

export default function () {
  const response = http.get(
    'https://api.example.com/api/products'
  );
  check(response, {
    'status is 200': (r) => r.status === 200,
  });
}
```

Replace the example URL with your actual endpoint.

Let's understand what's happening here.

- **vus: 1** — VUs stands for virtual users. We're simulating one user.
- **duration: '30s'** — The test runs for 30 seconds.
- **http.get()** — Each iteration sends a GET request to our API.
- **check()** — We verify that the response status is HTTP 200.

Run the test:

```bash
k6 run api-baseline.js
```

This is our first automated performance test.

We're not trying to overwhelm the API. We're simply observing how it behaves when one virtual user repeatedly calls it.

### What should we look at in the results?

k6 provides several useful metrics.

Pay particular attention to response-time percentiles:

- **med or P50**: Median response time.
- **P90**: 90% of requests completed within this time.
- **P95**: 95% of requests completed within this time.
- **P99**: 99% of requests completed within this time.

Why do we need these percentiles?

Because average response time doesn't tell the whole story.

Imagine an API where most requests complete in 100 milliseconds, but a few take three seconds.

The average might still look acceptable, while some users experience a noticeably slow application.

That's why I'd capture P95 and P99 instead of relying only on averages.

## 4. Gradually Increase the Number of Virtual Users

Now that we've established a basic baseline, let's increase the workload.

Change the test configuration:

```javascript
export const options = {
  vus: 10,
  duration: '1m',
};
```

Run the test again.

We're now simulating 10 virtual users for one minute.

Next, repeat the experiment with:

- 20 virtual users
- 50 virtual users
- 100 virtual users

Each virtual user repeatedly calls the endpoint.

The important thing is to compare the results between tests.

For example, imagine we observe the following:

| VUs | Avg Response Time | P95 | Error Rate |
|-----|-------------------|-----|------------|
| 1   | 120 ms            | 135 ms | 0%       |
| 10  | 145 ms            | 180 ms | 0%       |
| 20  | 210 ms            | 350 ms | 0%       |
| 50  | 580 ms            | 1.2 s  | 2%       |
| 100 | 2.1 s             | 4.5 s  | 15%      |

*Illustrative results only. These are not actual measurements from a tested API.*

Look at what is happening.

At one virtual user, the API responds in approximately 120 milliseconds.

At 20 users, response time has increased, but the API is still behaving reasonably.

At 50 users, latency has increased significantly.

At 100 users, we're seeing higher latency and failed requests.

We've learned something useful. The API behaves differently as concurrency increases. But have we found its maximum capacity? No.

We've only observed how it behaves under these particular test conditions. We haven't yet isolated the cause of the degradation or established a maximum sustainable throughput.

That distinction is important.

## 5. Understand What the Results Actually Tell You

Suppose your API responds successfully to 100 virtual users.

Can you now say it supports 100 concurrent users in production?

Not quite.

A virtual user is a simulated client executing a test scenario. It doesn't necessarily correspond to one simultaneous HTTP request.

For example, a virtual user might:

1. Send an API request.
2. Wait for the response.
3. Think for two seconds.
4. Send another request.

During the two-second pause, that virtual user isn't necessarily keeping an HTTP request in flight.

Also, our simple k6 example doesn't include a realistic user journey, authentication, multiple endpoints, or pauses between actions.

It is a useful starting point, but not a complete representation of production traffic.

There are other factors to consider:

- **The API server**: Is CPU or memory becoming a bottleneck?
- **The database**: Are queries taking longer as more requests arrive?
- **Connection pools**: Is the application running out of available database or HTTP connections?
- **Network**: Are network latency or connection establishment affecting results?
- **The load generator**: Can the machine running k6 generate enough traffic without becoming the bottleneck itself?
- **The test environment**: Is it comparable to production in terms of resources, configuration, and dependencies?

Without considering these factors, it's easy to misinterpret performance results.

## 6. Establish Your First Performance Baseline

At this point, I'd document the results rather than immediately trying to push the API harder.

For every test, capture:

- Test configuration (VUs, duration, endpoints)
- Response time percentiles (P50, P90, P95, P99)
- Throughput (requests per second)
- Error rate and error types
- Resource utilization (CPU, memory, network, disk)

Also record the environment:

- API version
- Server configuration
- Database configuration
- Test machine specifications
- Test date and time
- Whether caching was enabled
- Whether authentication was included

This matters because performance results are meaningful only in the context of the environment in which they were measured.

If you change the database configuration or deploy a new version of the API, the previous baseline may no longer represent the current system.

A baseline gives you something to compare against when the application changes.

It also helps you identify performance regressions before they become production problems.

## 7. What Comes Next?

We've now done something important.

We've built an API, sent individual requests, introduced concurrency, and measured how response times and errors change as the workload increases.

But several questions remain unanswered.

For example:

- How many requests per second can the API actually process?
- How many requests can be in flight simultaneously?
- Why does increasing response time increase the concurrency required to sustain a given throughput?
- How do we determine the maximum sustainable load?
- What happens when we exceed that limit?

These are different questions, and they deserve a closer look.

In the next article, I'd like to explore the relationship between RPS, TPS, and concurrency.

We'll look at why an API supporting 100 requests per second doesn't necessarily mean it can handle only 100 simultaneous requests, and how response time influences the number of requests in flight.

---

**Concluding:**

One thing I've learned is that getting an API to work and understanding how it performs are two very different engineering tasks.

Functional testing tells us whether an endpoint behaves as expected for the tested scenarios.

Performance testing tells us how that endpoint behaves as the workload changes.

You don't need to start by simulating thousands of users or trying to break your API. Start small.

Measure one request. Introduce concurrency gradually. Observe response times and errors. Document what you find.

Before asking how much traffic your API can handle, first understand how it behaves under the traffic you're already giving it.

An API isn't production-ready just because it returns the right response. You also need to understand how it behaves when the requests start piling up.

---

*This is Part 1 of a series on API performance testing. Stay tuned for Part 2: Understanding RPS, Throughput, and Concurrency.*