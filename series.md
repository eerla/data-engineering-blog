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
    <div class="series-section">
      <h2 class="series-title">{{ series_name }}</h2>
      <p style="color: var(--text-light); margin-bottom: 2rem;">{{ series_name | replace: "-", " " | capitalize }} series description.</p>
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