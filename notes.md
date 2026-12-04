---
layout: default
title: یادداشت‌ها
description: "یادداشت‌های شخصی و گزارش‌های صعود کاوه‌ رضائی‌شیراز در یک فهرست."
permalink: /notes/
lang: fa-IR
dir_attr: rtl
body_class: notes-hub
last_modified_at: 2026-12-04
---

<h1>یادداشت‌ها</h1>
<p>یادداشت‌های شخصی و گزارش‌های صعود اینجا در یک فهرست هستند.</p>
{% include hub-filter.html toolname="filter_notes" tooldescription="Filter notes and climb reports listed on this page by title or summary text." %}
<ol class="note-list" data-hub-list>
  {% assign notes = site.blog | where_exp: "post", "post.layout != 'redirect'" | sort: "date" | reverse %}
  {% for post in notes %}
  {% include note-list-item.html post=post %}
  {% endfor %}
</ol>
