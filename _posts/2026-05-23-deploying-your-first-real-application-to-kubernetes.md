---
layout: post
title: "Deploying Your First Real Application to Kubernetes"
date: 2026-05-23
categories: data-engineering
tags: []
series: \"Platform Engineering"
canonical_url: "https://medium.com/@think-data/deploying-your-first-real-application-to-kubernetes-c63f0884710b"
original_url: "https://medium.com/@think-data/deploying-your-first-real-application-to-kubernetes-c63f0884710b"
---

- Kubernetes orchestrates containers across machines
- Kubernetes continuously maintains desired state

But eventually every beginner reaches the same point:

> **“Okay… I understand Kubernetes conceptually. But how do real applications actually get deployed?”**

And that’s where many tutorials suddenly become overwhelming.

You immediately see:

- massive YAML files
- dozens of Kubernetes objects
- unfamiliar terminology everywhere

But underneath all that complexity, Kubernetes objects are actually solving very practical problems. So instead of memorizing definitions, let’s build a small realistic application step by step and understand:

> **why each Kubernetes component exists?**

That approach makes Kubernetes far easier to understand.

Kubernetes Architecture

### What We’re Building

Suppose we have a small backend API.

Very simple:

- receives HTTP requests
- talks to a database later
- runs inside containers

We already containerized it using Docker in the previous article.

Now we want Kubernetes to:

- run multiple copies
- expose it to users
- manage configuration
- safely handle secrets

This is how real production applications are deployed.

### The First Problem — How Do We Run the App?

Suppose we want:

- 3 copies of our API
- always running
- automatically restarted if failures happen

This is where ***Deployments*** enter the picture.

### Deployments — Keeping Applications Alive

A Deployment tells Kubernetes: **“How many copies of my application should exist?”**

That’s its primary job.

For example:

`I want 3 replicas of my API application running.`
Kubernetes then continuously works to maintain that state.

If:

- a container crashes
- a Pod dies
- a machine fails

**Kubernetes** automatically recreates the missing application instances. This is why Deployments are one of the most important Kubernetes objects.

#### Our First Deployment YAML

Now let’s see what this looks like.

Create a file:

`deployment.yaml`
Add:

```
apiVersion: apps/v1
kind: Deployment
metadata:
  name: my-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: my-api
  template:
    metadata:
      labels:
        app: my-api
    spec:
      containers:
        - name: my-api-container
          image: my-api:v1
          ports:
            - containerPort: 5000
```
At first glance, this may look intimidating. But it’s actually describing something very simple.

#### Let’s Translate This into Plain English

This YAML is basically saying:

```
Create a Deployment called "my-api"
Run 3 copies of my application
Use the Docker image:
my-api:v1
Expose port 5000 inside the container
```
That’s really it.

Most Kubernetes YAML becomes much less scary once you mentally translate it back into plain English.

### What Happens After Applying This?

When you run:

`kubectl apply -f deployment.yaml`
Kubernetes:

- receives the request
- stores desired state
- schedules Pods
- starts containers
- continuously monitors them

Exactly the orchestration flow we learned in the previous article.

#### But There’s a Big Problem Now

Our application is running. But how do users actually reach it? Pods are temporary. Their IP addresses change constantly.

If a Pod restarts:

- networking changes
- addresses change
- traffic breaks

This is where ***Services*** become necessary.

### Services — Stable Networking for Unstable Pods

A Service gives applications ***a stable network identity****.*

Instead of talking directly to Pods, traffic talks to the Service. The Service then forwards requests to healthy Pods automatically. You can think of a Service as ***a stable traffic manager sitting in front of changing Pods.***

#### Our First Service YAML

Create another file:

`service.yaml`
Add:

```
apiVersion: v1
kind: Service
metadata:
  name: my-api-service
spec:
  selector:
    app: my-api
  ports:
    - port: 80
      targetPort: 5000
  type: LoadBalancer
```
#### What This Service Is Actually Doing

Again, let’s simplify it mentally.

This Service says:

```
Find all Pods with label:
app=my-api
Forward incoming traffic
from port 80
to container port 5000
```
The label system is extremely important in Kubernetes. Services use labels to discover Pods dynamically. That’s how Kubernetes handles constantly changing infrastructure.

### Why Labels Matter So Much

Notice this part from earlier:

```
labels:
  app: my-api
```
And now this:

```
selector:
  app: my-api
```
That’s how Kubernetes connects resources together.

Labels act like tags.

They allow:

- Services to find Pods
- Deployments to manage Pods
- Kubernetes to organize workloads

This becomes one of Kubernetes’ most powerful design patterns.

### Now Our Application Is Reachable

At this point:

- Pods are running
- traffic can reach them
- Kubernetes can restart failed containers

Our application is now behaving like a real distributed system. But another problem quickly appears.

### The Configuration Problem

Suppose our application needs:

```
DATABASE_HOST
API_URL
REDIS_HOST
ENVIRONMENT
```
Hardcoding these values directly inside code becomes painful.

Why?

Because:

- development differs from production
- staging differs from testing
- infrastructure changes constantly

Rebuilding Docker images for every small configuration change would be a nightmare.

This is where ***ConfigMaps*** become useful.

### ConfigMaps — External Configuration for Applications

A ConfigMap allows Kubernetes to inject configuration into applications.

Instead of hardcoding values into code or Docker images, configuration lives outside the application.

This is extremely important in modern infrastructure.

#### Example ConfigMap

Create:

`configmap.yaml`
Add:

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: my-api-config
data:
  APP_ENV: production
  LOG_LEVEL: info
  API_URL: https://api.mycompany.com
```
#### What This Actually Means

This simply says:

```
Store reusable application configuration
inside Kubernetes
```
That’s it.

Now our application can read:

- APP\_ENV
- LOG\_LEVEL
- API\_URL

without rebuilding the container image. This separation becomes extremely powerful at scale.

### Injecting ConfigMaps into the Application

Now we connect the ConfigMap into our Deployment.

Inside the Deployment YAML:

```
envFrom:
  - configMapRef:
      name: my-api-config
```
Now Kubernetes automatically injects those values as environment variables.

Our container suddenly receives:

```
APP_ENV=production
LOG_LEVEL=info
API_URL=https://api.mycompany.com
```
without modifying application code.

#### But Some Configuration Is Sensitive

Not all configurations should be public.

Applications also need:

- database passwords
- API keys
- tokens
- credentials

We should NEVER hardcode these into:

- source code
- Git repositories
- Docker images

This is where ***Secrets*** enter the picture.

### Secrets — Secure Configuration Storage

Secrets are very similar to ConfigMaps.

The difference is simple:

```
ConfigMap → normal configuration
Secret → sensitive configuration
```
That’s the easiest beginner mental model.

#### Example Secret

Create:

`secret.yaml`
Add:

```
apiVersion: v1
kind: Secret
metadata:
  name: my-api-secret
type: Opaque
stringData:
  DB_PASSWORD: super-secret-password
```
Now Kubernetes stores sensitive values separately from normal configuration.

### Why This Separation Matters

As systems grow larger:

- hundreds of services exist
- teams share clusters
- credentials rotate constantly

Separating:

- application code
- normal configuration
- sensitive secrets

becomes critically important for operational safety.

This is why Kubernetes introduced:

- ConfigMaps
- Secrets

as separate abstractions.

### Putting Everything Together

At this point, our Kubernetes application now has:

```
Deployment
→ Keeps application replicas alive
Service
→ Provides stable networking
ConfigMap
→ Supplies configuration
Secret
→ Stores sensitive credentials
```
And suddenly Kubernetes starts feeling much more practical. These objects are not random terminology. They are solutions to very real operational problems.

### The Bigger Picture

Notice how every Kubernetes abstraction emerged from infrastructure pain:

```
+-----------------------------------------------------------+
| Problem                             | Kubernetes Solution |
| ----------------------------------- | ------------------- |
| Applications crash                  | Deployment          |
| Pods constantly change IPs          | Service             |
| Config changes between environments | ConfigMap           |
| Credentials should not live in code | Secret              |
+-----------------------------------------------------------+
```
This is the most important way to learn Kubernetes. Not by memorizing object definitions.

But by understanding **what operational problem each abstraction solves**.

### Why Kubernetes YAML Feels Overwhelming Initially

Most beginners see YAML like this:

```
apiVersion:
kind:
metadata:
spec:
```
…and immediately feel intimidated.

But Kubernetes YAML is really just:

> a declaration of desired state.

You are simply describing:

- what should exist
- how many copies should run
- how traffic should flow
- what configuration applications need

Kubernetes handles the rest.

### The Mental Model to Keep

If earlier articles taught:

> **Containers isolate applications Docker packages environments Kubernetes orchestrates infrastructure**

Then this article should leave you with one new practical realization:

> **Kubernetes objects are simply reusable infrastructure building blocks solving common operational problems.**

Once that idea clicks…

Kubernetes stops feeling like:

- random YAML
- endless terminology
- infrastructure magic

And starts feeling like:

> **a carefully designed operating system for running distributed applications reliably.**

***If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modelling, fact tables, dimensions, and the patterns that make analytics work.***

***Thanks for reading and for keeping curiosity alive ❤️.***

Loved this article? I’ve created more in-depth resources to help you grow as a Data Engineer:

---

*Originally published on [Medium](https://medium.com/@think-data/deploying-your-first-real-application-to-kubernetes-c63f0884710b).*
