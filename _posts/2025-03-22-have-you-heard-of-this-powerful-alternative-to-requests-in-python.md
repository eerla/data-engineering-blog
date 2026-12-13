---
layout: post
title: "Have You Heard of This Powerful Alternative to Requests in Python?"
date: 2025-03-22
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/have-you-heard-of-this-powerful-alternative-to-requests-in-python-2f74cfdf6551"
original_url: "https://medium.com/@think-data/have-you-heard-of-this-powerful-alternative-to-requests-in-python-2f74cfdf6551"
---

### **Have You Heard of This Powerful Alternative to Requests in Python?**

If you’ve been working with Python for a while, you’ve probably used the **Requests** library to fetch data from an API or send an HTTP request. It’s been the go-to library for HTTP requests in Python for years. But recently, a newer, more powerful alternative has emerged: **HTTPX**.

So, what’s the difference? When should you use `requests`, and when should you switch to `httpx`? If you're confused, don’t worry—I’ve got you covered. In this blog, we’ll break it all down with clear explanations, practical examples, and real-world use cases.

By the end, you’ll not only understand the key differences between `requests` and `httpx`, but you’ll also be able to **choose the right tool for the job** and even explain it to others! Let’s dive in. 🚀

### 1️⃣ Requests: The Classic HTTP Library

Before we talk about `httpx`, let's first understand why `requests` became so popular in the first place.

### Why is Requests So Popular?

Python’s `requests` library is well-loved because: ✅ It’s simple and easy to use. ✅ It handles cookies, sessions, authentication, and headers automatically. ✅ It has built-in support for JSON handling. ✅ It’s widely used, meaning tons of documentation and community support.

### Basic Usage of Requests

Here’s how you can use `requests` to make a **GET** request:

```
import requests
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print(response.json())  # Print the JSON response
```
And here’s how you send a **POST** request:

```
import requests
data = {"title": "New Post", "body": "This is the body.", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)
print(response.status_code)  # 201 (Created)
print(response.json())  # Response body
```
💡 **Simple, right?** That’s why `requests` is so widely used—it just works!

However, there’s a catch…

### 2️⃣ The Problem with Requests: Blocking Execution

One major limitation of `requests` is that it’s **synchronous**.

This means **each request blocks the execution of your program** until it gets a response. If you’re making multiple requests (e.g., fetching data from multiple APIs), they will run **one after another**, causing delays.

Imagine you need to fetch data from three different APIs:

```
import requests
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]
for url in urls:
    response = requests.get(url)
    print(response.json())
```
This approach **blocks execution**, meaning each request **waits** for the previous one to finish before starting. If each API takes **2 seconds** to respond, the total time is **6 seconds**. 😨

The `httpx` library is like `requests` but with **superpowers**.

✨ **It supports both synchronous and asynchronous requests.** ⚡ **It’s faster because it can send requests in parallel.** 🌐 **It supports HTTP/2 for better performance.** 🔁 **It has built-in connection pooling for efficient networking.**

In short, if you need better performance and modern features, `httpx` is the way to go!

### Basic Usage of HTTPX (Synchronous Mode)

If you want to use `httpx` just like `requests`, you can!

```
import httpx
response = httpx.get("https://jsonplaceholder.typicode.com/posts/1")
print(response.json())  # Print the JSON response
```
Pretty much identical, right? But the real power of `httpx` comes when you **go async**.

### 4️⃣ The Game Changer: Asynchronous Requests in HTTPX

With `httpx`, you can send requests asynchronously using **asyncio**. This allows multiple requests to be sent at the same time, instead of waiting for each one to finish before sending the next.

### Example: Making Asynchronous Requests with HTTPX

```
import httpx
import asyncio
async def fetch_data(url):
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()
async def main():
    urls = [
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://jsonplaceholder.typicode.com/posts/2",
        "https://jsonplaceholder.typicode.com/posts/3"
    ]
    
    tasks = [fetch_data(url) for url in urls]
    responses = await asyncio.gather(*tasks)
    
    for res in responses:
        print(res)
asyncio.run(main())
```
💡 **What’s happening here?** Instead of making requests one by one, `asyncio.gather()` sends them **all at once**, drastically reducing the total execution time!

🔄 **If each request takes 2 seconds, this will complete in just 2 seconds instead of 6!**

### 5️⃣ Key Differences: Requests vs HTTPX

```
--------------------------------------------------------------------------------------------------------
| Feature                 | requests                         | httpx                                   |
|-------------------------|----------------------------------|-----------------------------------------|
| Sync & Async Support    | ❌ Only synchronous              | ✅ Supports both                       |
| Performance             | 🚶‍♂️ Slower (blocking I/O)          | 🚀 Faster (async & connection pooling) |
| HTTP/2 Support          | ❌ No                            | ✅ Yes                                 |
| Streaming Responses     | ✅ Yes                           | ✅ Yes                                 |
| Connection Pooling      | ✅ Yes (via Session)             | ✅ More efficient                      |
| Async Parallel Requests | ❌ No                            | ✅ Yes                                 |
| Retries                 | ✅ Yes (via `requests.adapters`) | ✅ Yes (built-in)                      |
| Python Versions         | ✅ 3.x                           | ✅ 3.6+                                |
--------------------------------------------------------------------------------------------------------
```
### 6️⃣ When Should You Use Requests vs HTTPX?

```
------------------------------------------------------------------------------
| Scenario                                         | Use requests| Use httpx |
|--------------------------------------------------|-------------|-----------|
| Simple API calls                                 | ✅          | ✅        |
| Asynchronous (non-blocking) requests             | ❌          | ✅        |
| Fetching data from multiple sources concurrently | ❌          | ✅        |
| Need HTTP/2 support                              | ❌          | ✅        |
| Simple authentication & headers                  | ✅          | ✅        |
| Scraping websites                                | ✅          | ✅        |
| Large-scale applications with high concurrency   | ❌          | ✅        |
------------------------------------------------------------------------------
```
### Rule of Thumb

- Use `requests` if you need a **simple, synchronous** HTTP client.
- Use `httpx` if you need **asynchronous capabilities** or **better performance** in large-scale applications.

> measure the time taken to fetch data from multiple URLs using both `requests` and `httpx` (async).

```
import time
import requests
import httpx
URLS = ["https://jsonplaceholder.typicode.com/posts/1"] * 5
# Using requests (Synchronous)
start = time.time()
for url in URLS:
    requests.get(url)
print("Requests Time:", time.time() - start)
# Using httpx (Asynchronous)
import asyncio
async def fetch_all():
    async with httpx.AsyncClient() as client:
        tasks = [client.get(url) for url in URLS]
        await asyncio.gather(*tasks)
start = time.time()
asyncio.run(fetch_all())
print("HTTPX (Async) Time:", time.time() - start)
```
### 7️⃣ Final Thoughts

- If you’re building a **quick script**, `requests` is fine.
- If you need **high performance & concurrency**, `httpx` is the better choice.
- Async programming is the future, and `httpx` prepares you for that shift.

🚀 **Want to level up?** Try using `httpx.AsyncClient()` in your next project!

Let me know in the comments if you have any questions or need more examples! 💬

> Have you tried `httpx`? What’s your experience? Drop your thoughts in the comments!

***If you are aspiring Data Engineer or a Data Engineer trying to add more weight to your skill bag or even if you are interested in topics like this, please do hit the Follow 👉 and Clap 👏 show your support, it might not be much but definitely boosts my confidence to pump more use case based content on different Data Engineering tools.***

---

*Originally published on [Medium](https://medium.com/@think-data/have-you-heard-of-this-powerful-alternative-to-requests-in-python-2f74cfdf6551).*
