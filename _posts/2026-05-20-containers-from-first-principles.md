---
layout: post
title: "Containers From First Principles"
date: 2026-05-20
categories: data-engineering
tags: []
series: \"AI Engineering"
canonical_url: "https://medium.com/@think-data/containers-from-first-principles-2767ddbeb31c"
original_url: "https://medium.com/@think-data/containers-from-first-principles-2767ddbeb31c"
---

#### The clearest explanation of containers, Docker, and why modern infrastructure depends on them

You’ve probably spent hours watching videos and reading articles about containers and Docker, wondering how they all connect to Kubernetes. I’ve been there. That’s exactly why I wrote this — so you don’t have to keep searching. This is the one that finally makes sense.

Most developers can run a **Docker container** long before they actually understand what a container is.

They memorize commands like:

`docker run nginx`
They hear terms like:

- Docker
- containers
- images
- Kubernetes
- pods

…but the mental model underneath often stays blurry.

- Is a container a virtual machine?
- Is Docker the container?
- What actually happens when a container starts?
- Why are containers “lightweight”?
- What exactly is being isolated?
- And why did containers completely reshape modern infrastructure?

This article rebuilds the entire idea of containers from first principles — slowly, visually, and without assuming deep systems knowledge.

By the end, you should understand:

- what a container actually is
- why containers exist
- how they work internally
- why Docker changed everything
- why Kubernetes became necessary afterward

**Most importantly: You should stop treating containers like magic.**

### Before Containers: The Original Problem

To understand containers, we first need to understand the world before containers existed.

Imagine you build a Python web application on your laptop. Everything works perfectly. You deploy it to a server.

Suddenly:

- dependencies break
- libraries mismatch
- environment variables differ
- runtime versions conflict
- the app crashes

This became one of the most famous problems in software engineering:

> “It works on my machine.”

And honestly, this problem was brutal for years.

### The Traditional Deployment Model

Originally, applications were deployed directly onto physical servers.

One machine. One operating system. Multiple applications sharing everything.

Like this:

```
Physical Server
├── App A
├── App B
├── App C
└── Shared Operating System
```
This caused massive problems.

If App A:

- consumed too much memory
- upgraded a shared library
- changed system configurations

…it could accidentally break App B and App C.

Applications became tightly coupled to the machine itself.

Servers slowly turned into fragile snowflakes:

- difficult to reproduce
- risky to update
- terrifying to touch

### Virtual Machines: The First Major Solution

The industry responded with **Virtual Machines (VMs)**.

Instead of sharing one operating system directly, we introduced a **hypervisor**. The hypervisor allows multiple virtual computers to run on one physical machine.

Now the system looked like this:

```
Physical Server
└── Hypervisor
    ├── Virtual Machine 1
    │   ├── Guest OS
    │   └── App A
    │
    ├── Virtual Machine 2
    │   ├── Guest OS
    │   └── App B
    │
    └── Virtual Machine 3
        ├── Guest OS
        └── App C
```
This was revolutionary.

Each application now had:

- its own operating system
- its own dependencies
- isolated environments

One VM crashing usually wouldn’t affect another.

**Problem solved? Not entirely.**

### The Hidden Problem with Virtual Machines

VMs are powerful — but expensive.

Every VM includes:

- a full operating system
- system libraries
- virtual hardware
- background services

Even if your application is tiny, the VM is still heavy. Imagine renting an entire apartment building just to isolate one person. That’s essentially what VMs do.

This creates several problems:

- slower startup times
- higher memory usage
- duplicated operating systems
- inefficient resource usage
- operational overhead

Running hundreds or thousands of VMs becomes costly very quickly. The industry needed something lighter.

### The Critical Realization

At some point, engineers realized something important:

> Applications do not actually need their own entire operating system.

They only need:

- isolated execution
- isolated dependencies
- resource boundaries

This insight changed everything. Because underneath all applications, there was already one incredibly powerful thing managing isolation:

**The Linux kernel.**

### The Most Important Sentence in This Entire Article

A container is NOT a virtual machine.

A container is NOT magic.

A container is simply:

> An isolated process running on a shared operating system kernel.

That’s it. That single sentence is the foundation for understanding containers correctly.

### What Is a Process?

Before understanding containers, we need to understand processes.

Whenever you run a program:

- Chrome
- VS Code
- Spotify
- Python

…the operating system creates a process.

A process is basically:

- a running program
- with allocated memory
- CPU access
- file handles
- networking access
- execution state

Your operating system is constantly managing thousands of processes.

Normally, processes can:

- see other processes
- share the same filesystem
- compete for resources

Containers change this behavior.

### What Containers Actually Do

Containers create the illusion that a process has its own private world.

Inside a container, a process thinks:

- it has its own filesystem
- its own network interfaces
- its own process tree
- its own isolated environment

But underneath:

The same Linux kernel is still being shared.

This is the key difference between:

- containers
- virtual machines

### Containers vs Virtual Machines

***A VM virtualizes hardware.***

***A container virtualizes the operating system environment.***

That difference is enormous.

### Virtual Machine

```
App
Guest OS
Virtual Hardware
Hypervisor
Physical Server
```
### Container

```
App
Container Runtime
Shared Host OS Kernel
Physical Server
```
Containers are lighter because they do NOT boot full operating systems.

That means:

- faster startup
- lower memory usage
- higher density
- better portability

This is why containers became dominant in cloud infrastructure.

### So How Does Linux Create Isolation?

Now we get into the fascinating part.

Containers are built primarily using two Linux kernel features:

1. Namespaces
2. cgroups

These are the real superpowers behind containers.

Docker did not invent them.

Linux already had them.

Docker made them usable.

### Namespaces: Creating Fake Private Worlds

Namespaces isolate what a process can see. Think of namespaces like giving processes customized views of reality.

***For example:***

A process inside a PID namespace may think:

- it is process #1
- no other processes exist

Even though the machine may actually be running thousands of processes. Different namespaces isolate different things.

### PID Namespace

Controls process visibility.

Without namespaces:

`Process A can see Process B`
With PID namespaces:

```
Container A sees only its own processes
Container B sees only its own processes
```
Each container believes it has its own isolated process tree.

### Network Namespace

Controls networking.

Each container can have:

- its own IP address
- routing table
- ports
- network interfaces

To the container, it feels like its own tiny machine.

### Mount Namespace

Controls filesystem visibility. Containers can see isolated filesystem trees.

This allows:

- different applications
- different dependencies
- different runtimes

…to coexist safely on the same machine.

### cgroups (Control Groups): Resource Control

Namespaces provide isolation. cgroups provide limits.

Without cgroups, one application could consume:

- all CPU
- all memory
- all system resources

cgroups allow the kernel to enforce boundaries.

For example:

```
Container A
- Max Memory: 512MB
- Max CPU: 1 core
```
Now applications stop fighting uncontrollably for resources. This became essential for large-scale infrastructure.

### So, What Did Docker Actually Invent?

This is one of the most misunderstood parts of containers. Containers already existed before Docker. Linux had namespaces and cgroups (control groups) for years.

Docker’s real innovation was:

- packaging
- standardization
- developer experience
- portability
- tooling

Docker made containers easy enough for everyone. That changed the industry permanently.

### Docker’s Biggest Idea: Images

Docker introduced the concept of portable container images.

An image is basically:

- application code
- dependencies
- runtime
- filesystem snapshot
- startup instructions

Packaged into one reproducible unit.

This meant developers could finally say:

> “Run THIS exact environment everywhere.”

Not:

- “Install Python first”
- “Use Ubuntu 20”
- “Make sure package X exists”
- “Set these 14 environment variables”

The environment itself became portable. This was revolutionary.

### Image vs Container

This distinction is critical.

***A Docker image is a blueprint***

***A container is a running instance of that blueprint***

Like:

- class vs object
- recipe vs cooked meal

You can start many containers from one image.

### Why Containers Changed Everything

Containers solved multiple massive industry problems simultaneously.

They enabled:

- reproducible environments
- cloud portability
- faster deployments
- microservices
- elastic scaling
- CI/CD pipelines
- modern DevOps workflows

But they also created a new problem.

### The Next Problem: Too Many Containers

Running one container is easy. Running 10,000 containers is not.

Questions suddenly appeared:

- What happens if a container crashes?
- Which machine should run it?
- How do services discover each other?
- How do deployments update safely?
- How do containers scale automatically?

*This is the problem* ***Kubernetes*** *was built to solve. But that’s a story for the next article.*

### The Mental Model You Should Remember

If you remember only one thing from this article, remember this:

> **A container is just an isolated Linux process with controlled visibility and resource limits.**

That’s the foundation underneath:

- Docker
- Kubernetes
- cloud-native infrastructure
- modern deployment systems

Once you understand that, the rest of the ecosystem starts making sense. The magic disappears. And that’s when real understanding begins.

***If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modelling, fact tables, dimensions, and the patterns that make analytics work.***

***Thanks for reading and for keeping curiosity alive ❤️.***

---

*Originally published on [Medium](https://medium.com/@think-data/containers-from-first-principles-2767ddbeb31c).*
