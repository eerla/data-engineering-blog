---
layout: post
title: "Python’s Power Play: Multithreading and Multiprocessing."
date: 2023-09-04
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/pythons-power-play-multithreading-and-multiprocessing-3a051f8689d"
original_url: "https://medium.com/@think-data/pythons-power-play-multithreading-and-multiprocessing-3a051f8689d"
---

### Python’s Power Play: Multithreading and Multiprocessing.

#### ***Processes tend to be slower than Threads***

When dealing with tasks like sending hundreds or thousands of API requests, whether it’s in Python or PySpark, we often hear the terms “Multithreading” and “Multiprocessing” used interchangeably. Both of these are methods to make your program do several things at once, allowing it to handle multiple tasks simultaneously. However, they go about achieving this concurrency in slightly different manners and are better suited for different kinds of tasks.

Before diving into Multithreading and Multiprocessing, let’s take a moment to grasp the concepts of Threads and Processes.

*A Process is like a program that’s been brought into a computer’s memory along with everything it needs to work. It’s like giving the program its own special room and resources to be executed in the computer’s memory.*

*A Thread is like a tiny worker inside a big factory (process). Imagine the factory having many workers (threads) that share the same tools (memory space) to get their jobs done.*

***Multithreading*** involves using multiple threads within a single process. Threads share the same memory space and can access the same variables, making communication between threads relatively straightforward. However, due to Python’s Global Interpreter Lock (GIL), only one thread can execute Python bytecode at a time in a single process, which can limit the true parallelism of multithreading. Multithreading is often useful for I/O-bound tasks like network operations or file I/O.

Look at the simple example below showing differences using single thread vs Multithread to the execute the same program.

In the previous example, where we utilized multithreading in Python, the program took approximately 2 seconds to complete. The program’s purpose was straightforward: it merely paused for a couple of seconds. When we launched 10 threads, all of them finished almost simultaneously. This means that all the iterations ran concurrently.

In contrast, when we used a single thread, the same program took roughly 20 seconds to finish. This occurred because the program had to wait for 2 seconds ten times in a sequential manner.

***Multiprocessing*** involves creating multiple separate processes, each with its own memory space and Python interpreter. This allows true parallel execution since each process runs independently of the others. Multiprocessing is suitable for CPU-bound tasks, where significant computational work is done.

In the previously demonstrated example utilizing Multiprocessing, the program executed in approximately 0.4 seconds. The task at hand was quite straightforward, involving a brief sleep for a couple of seconds. Although the execution time was slightly longer than when using multithreading, it was considerably faster than employing a single process.

In contrast, the single-process implementation below vividly illustrates that sleeping for 2 seconds five times resulted in an execution time of around 10 seconds.

---

*Originally published on [Medium](https://medium.com/@think-data/pythons-power-play-multithreading-and-multiprocessing-3a051f8689d).*
