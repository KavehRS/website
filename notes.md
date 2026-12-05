---
layout: default
title: یادداشت‌ها
description: "یادداشت‌های شخصی و گزارش‌های صعود کاوه رضائی‌شیراز در یک فهرست."
permalink: /notes/
lang: fa-IR
dir_attr: rtl
body_class: notes-hub
last_modified_at: 2026-12-05 06:25:00 +0330
---

<h1>یادداشت‌ها</h1>
<p>یادداشت‌های شخصی و گزارش‌های صعود اینجا در یک فهرست هستند.</p>
{% include hub-filter.html toolname="filter_notes" tooldescription="Filter notes and climb reports listed on this page by title or summary text." %}
<p id="notes-period-heading" class="notes-period-heading" aria-live="polite"></p>
<ol class="note-list" data-hub-list data-notes-periods>
  {% assign notes = site.blog | where_exp: "post", "post.layout != 'redirect'" | sort: "date" | reverse %}
  {% for post in notes %}
  {% include note-list-item.html post=post %}
  {% endfor %}
</ol>
<nav class="notes-period-nav" aria-label="صفحه‌بندی سال، فصل و نوع یادداشت">
  <div class="notes-period-field">
    <label for="notes-period">صفحه</label>
    <select id="notes-period" name="period"></select>
  </div>
  <div class="notes-period-field">
    <label for="notes-kind">نوع</label>
    <select id="notes-kind" name="kind">
      <option value="">همه</option>
      <option value="personal">Personal note</option>
      <option value="mountaineering">Mountaineering</option>
    </select>
  </div>
</nav>
<script src="{{ '/assets/js/notes-period-pager.js' | relative_url }}?v=kind-filter-1405" defer></script>
