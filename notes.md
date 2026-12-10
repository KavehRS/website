---
layout: default
title: یادداشت‌ها | گزارش صعود، سنگ‌نوردی و اسکی کوهستان
description: "یادداشت‌های شخصی، گزارش صعود قله‌های البرز، سنگ‌نوردی، یخ‌نوردی و ترجمه‌های فارسی اسکی کوهستان و بهمن‌شناسی از کاوه رضائی‌شیراز."
permalink: /notes/
lang: fa-IR
dir_attr: rtl
body_class: notes-hub
last_modified_at: 2026-12-07
---

<h1>یادداشت‌ها</h1>
<p>یادداشت‌های شخصی، گزارش‌های صعود، سنگ‌نوردی و یخ‌نوردی، و یادداشت‌های فارسی اسکی کوهستان (کوهنوردی با اسکی) و بهمن‌شناسی اینجا در یک فهرست هستند.</p>
<p>ترجمه‌های فارسی گزارش‌های <span dir="ltr" lang="en">American Alpine Journal</span> در فهرستی جدا آمده‌اند: <a href="{{ '/aaj/' | relative_url }}">آمریکن آلپاین ژورنال</a>.</p>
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
