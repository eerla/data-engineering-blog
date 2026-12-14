---
layout: default
title: "Series"
---

<div class="page-header">
  <h1 class="page-title">Content Series</h1>
  <p class="page-subtitle">Organized deep dives into data engineering topics.</p>
</div>

<div class="container">
  {% assign series_posts = site.posts | where_exp: "post", "post.series" %}
  {% assign series_names = series_posts | map: "series" | uniq | sort %}
  
  {% for series_name in series_names %}
    {% assign series_items = series_posts | where: "series", series_name | sort: "date" | reverse %}
    
    {% assign series_desc = "" %}
    {% if series_name == "PySpark Deep Dive" %}{% assign series_desc = "Mastering PySpark for large-scale data processing and optimization." %}
    {% elsif series_name == "AI Engineering" %}{% assign series_desc = "Practical insights on leveraging AI in engineering workflows." %}
    {% elsif series_name == "Career Growth" %}{% assign series_desc = "Navigating the path from engineer to lead and beyond." %}
    {% elsif series_name == "Data Architecture" %}{% assign series_desc = "Designing scalable data platforms: lakes, warehouses, and mesh." %}
    {% elsif series_name == "SQL & Databases" %}{% assign series_desc = "Advanced SQL patterns, database internals, and query optimization." %}
    {% elsif series_name == "Delta Lake Internals" %}{% assign series_desc = "Deep dive into Delta Lake's ACID guarantees and transaction log." %}
    {% elsif series_name == "Airflow in Practice" %}{% assign series_desc = "Real-world Airflow patterns, anti-patterns, and best practices." %}
    {% elsif series_name == "Streaming vs Batch" %}{% assign series_desc = "When to stream, when to batch, and how to choose." %}
    {% elsif series_name == "Data Pipelines" %}{% assign series_desc = "Building reliable, observable, and maintainable data pipelines." %}
    {% elsif series_name == "Platform Engineering" %}{% assign series_desc = "Containers, Kubernetes, and infrastructure for data teams." %}
    {% elsif series_name == "System Design" %}{% assign series_desc = "Architectural decisions and tradeoffs in data systems." %}
    {% elsif series_name == "Data Engineering Myths" %}{% assign series_desc = "Common misconceptions that cost companies time and money." %}
    {% elsif series_name == "Performance Tuning" %}{% assign series_desc = "Optimizing Spark, SQL, and distributed systems for speed." %}
    {% elsif series_name == "MLOps & Feature Stores" %}{% assign series_desc = "Feature engineering, model serving, and ML pipelines." %}
    {% else %}{% assign series_desc = "Curated collection of posts on this topic." %}{% endif %}
    
    <div class="series-section">
      <h2 class="series-title">{{ series_name }}</h2>
      <p style="color: var(--text-light); margin-bottom: 2rem;">{{ series_desc }}</p>
      <ul class="series-list">
        {% for post in series_items %}
          <li class="series-item">
            <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
            <span class="series-date">{{ post.date | date: "%b %d, %Y" }}</span>
          </li>
        {% endfor %}
      </ul>
    </div>
  {% endfor %}
  
  {% if series_names.size == 0 %}
    <div class="series-section">
      <p style="color: var(--text-light);">No series defined yet. Add <code>series: "Series Name"</code> to post front matter to create series.</p>
    </div>
  {% endif %}
</div>