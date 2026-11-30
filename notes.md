---
layout: default
title: یادداشت‌ها
description: "یادداشت‌های شخصی و گزارش‌های صعود کاوه‌ رضائی‌شیراز در یک فهرست."
permalink: /notes/
lang: fa-IR
dir_attr: rtl
body_class: notes-hub
---

<h1>یادداشت‌ها</h1>
<p>یادداشت‌های شخصی و گزارش‌های صعود اینجا در یک فهرست هستند.</p>
{% include hub-filter.html toolname="filter_notes" tooldescription="Filter notes and climb reports listed on this page by title or summary text." %}
<ol class="note-list" data-hub-list>
  {% assign notes = site.blog | where_exp: "post", "post.layout != 'redirect'" | sort: "date" | reverse %}
  {% for post in notes %}
  {% include note-label.html post=post %}
  <li>
    <div class="note-meta">
      <span>{{ note_label }}</span>
      {% if post.date %}
      <time datetime="{{ post.date | date_to_xmlschema }}">{% include jalali-date.html date=post.date %}</time>
      {% endif %}
    </div>
    <h3><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h3>
    {% if post.description %}
    <p lang="fa" dir="rtl">{{ post.description }}</p>
    {% endif %}
  </li>
  {% endfor %}
</ol>
