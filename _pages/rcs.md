---
title: منابع آموزشی مقدماتی هلال احمر (1400)
description: منابع و جزوه‌های آموزشی مقدماتی هلال احمر شامل کمک‌های اولیه و آمادگی در مخاطرات.
layout: about
permalink: /mount/rcs/
published: true
lang: fa-IR
dir_attr: rtl
last_modified_at: 2026-12-27
---
# منابع آموزشی مقدماتی هلال احمر (1400)

- [جزوه کمک های اولیه](</assets/mount/rcs/2جزوه.pdf>)
- [جزوه پایه داوطلبی](</assets/mount/rcs/جزوه پایه داوطلبی.pdf>)
- [کتابچه آمادگی در مخاطرات](</assets/mount/rcs/کتابچه آمادگی در مخاطرات 1400.04.14 (1).pdf>)

## سایر منابع کمکی و ویدیو‌ها

{% assign rcs_dir = "/assets/mount/rcs/آموزش امداد وکمک های اولیه/" %}
{% assign rcs_files = site.static_files | where_exp: "file", "file.path contains rcs_dir" | sort: "path" %}
<ul>
{%- for file in rcs_files %}
  <li><a href="{{ file.path | relative_url | replace: '#', '%23' }}">{{ file.path | remove_first: rcs_dir | replace: '/', ' / ' | replace: 'ي', 'ی' | replace: 'ك', 'ک' }}</a></li>
{%- endfor %}
</ul>
