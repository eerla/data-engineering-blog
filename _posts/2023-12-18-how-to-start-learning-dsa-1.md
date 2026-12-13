---
layout: post
title: "How to start learning DSA?"
date: 2023-12-18
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/how-to-start-learning-dsa-520920374acf"
original_url: "https://medium.com/@think-data/how-to-start-learning-dsa-520920374acf"
---

In the vast landscape of software development, the mastery of Data Structures and Algorithms (DSA) stands as a cornerstone of proficiency and innovation. DSA serves as the bedrock upon which the architecture of efficient, scalable, and optimized software solutions is built. It’s not merely a theoretical concept but a practical toolkit that empowers developers to craft elegant, high-performance applications, making it a fundamental area of expertise in the software field.

DSA forms the backbone of problem-solving in programming, offering a systematic approach to organizing and manipulating data effectively. Understanding data structures enables developers to store, retrieve, and manipulate information in a way that maximizes efficiency, while algorithms provide the procedural instructions for solving computational problems.

The significance of DSA reverberates across various domains, from creating lightning-fast search engines to designing complex machine learning algorithms, from optimizing database systems to developing cutting-edge applications in fields like artificial intelligence and cryptography. Proficiency in DSA not only streamlines the development process but also enhances the ability to tackle real-world challenges efficiently.

Moreover, a profound understanding of DSA fosters a problem-solving mindset essential for excelling in technical interviews at top-tier tech companies. It transcends language-specific knowledge, as the principles learned can be applied across multiple programming languages and paradigms.

In essence, familiarity with Data Structures and Algorithms is not merely a choice but a necessity for any individual aspiring to thrive in the dynamic and competitive landscape of the software field. It is the catalyst that empowers developers to innovate, optimize, and create solutions that push the boundaries of what technology can achieve.

#### where do you start?

The first and foremost thing is dividing the total procedure into little pieces which need to be done sequentially. The complete process to learn DSA from scratch can be broken into 4 parts:

1. *Learn about Time and Space complexities*
2. *Learn the basics of individual Data Structures*
3. *Learn the basics of Algorithms*
4. *Practice Problems on DSA*

#### ***Learn about Time and Space complexities***

Data Structures and Algorithms (DSA) stand as an intriguing and crucial subject within the realm of software development. The primary goal behind employing DSA techniques is to effectively and efficiently solve problems. However, determining the efficiency of a program poses a pertinent challenge. This evaluation is quantified through complexities, categorized into two main types: ***Time Complexity and Space Complexity.***

***Time Complexity*** assesses the time required for code execution, while ***Space Complexity*** measures the necessary memory space for successful code functionality. A common term encountered in DSA is *Auxiliary Space*, denoting the additional space utilized beyond the input data structure.

Both complexities are evaluated concerning the input parameters. Nevertheless, evaluating time requirements involves various factors such as the number of operations performed, device speed, and data transfer speed for online executions. Ascertaining efficiency in such scenarios necessitates a solution: asymptotic notation.

***Asymptotic notation***, a mathematical tool, calculates the time needed based on input size without code execution. By disregarding system-dependent constants, it focuses solely on the number of modular operations across the entire program. Three prevalent asymptotic notations describe algorithmic time complexity:

> 1\. Big-O Notation (Ο): Specifically denotes the worst-case scenario. 2. Omega Notation (Ω): Specifically illustrates the best-case scenario. 3. Theta Notation (θ): Represents the average complexity of an algorithm.

These notations assist in understanding the rate of growth of algorithms. Among them, Big O Notation remains widely used for code analysis, providing an upper limit for code running time or memory usage concerning input size. Understanding and applying these notations are pivotal in comprehending and optimizing program efficiency and performance in the software development landscape.

**Searching Algorithms** *are used to find a specific element in an array, string, linked list, or some other data structure.*

**Sorting Algorithms** *are used to rearrange a given array or list elements according to a comparison operator on the elements. The comparison operator is used to decide the new order of element in the respective data structure.*

***Backtracking*** *is a variation of recursion. In backtracking, we solve the sub-problem with some changes one at a time and remove that change after calculating the solution of the problem to this sub-problem. It takes every possible combination of problems in order to solve them.*

*A* ***greedy algorithm*** *is a method of solving problems with the most optimal option available. It’s used in such situations where optimization is required i.e. where the maximization or the minimization is required.*

***Dynamic programming*** *stands as a crucial algorithm frequently featured in coding interviews. It operates on the foundation of recursion, offering an enhanced and optimized approach to this recursive technique. This methodology proves beneficial for a wide array of problems wherein the solution relies on solving sub-problems. At its core, dynamic programming involves storing solutions to these sub-problems and subsequently utilizing these precomputed results when needed. This strategic storage and retrieval of solutions prevent redundant recalculations, thereby optimizing the overall process. By deriving the final solution from smaller sub-problem solutions, dynamic programming efficiently tackles complex problems by leveraging previously computed results, thereby significantly enhancing computational efficiency.*

***Tree traversal*** *encompasses the systematic exploration of all nodes within a tree data structure. It involves accessing and processing each node in a methodical manner. Several traversal techniques exist:*

> **In-Order Traversal:** Visits nodes in the sequence of left subtree, root node, and right subtree. Commonly utilized in binary search trees.

> **Pre-Order Traversal:** Visits nodes in the order of root node, left subtree, and right subtree.

> **Post-Order Traversal:** Visits nodes in the order of left subtree, right subtree, and root node.

> **Level-Order Traversal:** Involves visiting each level of the tree from left to right. It starts from the root node, visits nodes on each level successively until reaching the last level.

***Graph algorithms*** *form a critical part of computational problem-solving. Here are some essential graph algorithms:*

***Breadth First Search (BFS):*** Explores all vertices reachable from a given source vertex in a graph.

***Depth First Search (DFS):*** Traverses all vertices reachable from a source vertex, delving as far as possible along each branch before backtracking.

***Dijkstra’s Algorithm:*** Computes the shortest path between a specific source vertex and all other vertices in a weighted graph.

***Floyd-Warshall Algorithm:*** Computes the shortest path between all pairs of vertices in a weighted graph.

***Bellman-Ford Algorithm:*** Determines the shortest path in a graph with negative weight edges and detects negative weight cycles.

***Prim’s Algorithm:*** Computes the minimum spanning tree in a weighted, undirected graph.

***Kruskal’s Algorithm:*** Another approach to compute the minimum spanning tree in a weighted, undirected graph.

***Window Sliding*** *Technique is a computational technique that aims to reduce the use of nested loops and replace it with a single loop, thereby reducing the time complexity.*

> There are several types of sliding window techniques, including:

> **Fixed-size sliding window:** In this technique, the size of the window is fixed, and we move the window by one position at a time. This is often used to perform operations like finding the maximum or minimum value in a subarray of fixed size.

> **Variable-size sliding window:** In this technique, the size of the window changes dynamically, depending on the problem constraints. This technique is often used to find the minimum or maximum subarray whose sum is greater than or equal to a certain value.

### *Practice Problems on DSA:* Practice,PracticePractice,Practice,Practice,Practice,Practice,Practice,Practice,Practice,Practice,Practice.

Think you know what I mean! Regular practice of Data Structures and Algorithms (DSA) is an indispensable journey that fosters problem-solving skills, logical reasoning, and adaptability crucial in the dynamic tech landscape. It goes beyond excelling in coding interviews, nurturing the ability to break down complex problems, optimize solutions, and adapt diverse algorithms and structures. This ***iterative practice not only solidifies theoretical knowledge but also provides hands-on experience***, empowering individuals to innovate and develop high-performance software while cultivating resilience and analytical thinking essential in both professional and personal spheres.

There are several online platforms that offer resources and practice problems for Data Structures and Algorithms (DSA) to help individuals hone their skills. Here are some popular websites:

1. LeetCode: LeetCode provides a vast collection of coding problems covering various difficulty levels. It allows users to practice coding and algorithmic problems, often asked in coding interviews conducted by tech companies.
2. HackerRank: HackerRank offers coding challenges and competitions across different domains, including DSA. It provides a platform for users to solve problems, participate in contests, and improve coding skills.
3. CodeSignal: CodeSignal features a range of coding challenges and assessments, including DSA problems. It provides an adaptive learning system and interview preparation materials.
4. GeeksforGeeks: GeeksforGeeks is a comprehensive resource offering articles, tutorials, and practice problems on DSA topics. It’s a great platform for learning concepts and practicing problems of varying difficulty levels.

***If you are an aspiring Data Engineer or a Data Engineer trying to add more weight to your skill bag or even if you are interested in topics like this, please do hit the Follow 👉 and Clap 👏 show your support, it might not be much but definitely boosts my confidence to pump more usecase based content on different Data Engineering tools.***

---

*Originally published on [Medium](https://medium.com/@think-data/how-to-start-learning-dsa-520920374acf).*
