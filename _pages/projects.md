---
layout: default
title: پروژه‌ها | SKIMO و مدرسهٔ کوهنوردی تهران
heading: پروژه‌ها
description: "پروژه‌های کاوه رضائی‌شیراز و پروژه‌های مستقل مرتبط: SKIMO، مدرسهٔ کوهنوردی تهران، Logbook.rocks و واحد سنگ‌نوردی و صعود ورزشی."
permalink: /projects/
lang: fa-IR
dir_attr: rtl
area: projects
body_class: area-page
last_modified_at: 2026-12-27
---

{% include crumbs.html %}
<h1>پروژه‌ها</h1>
<p>هر کدام از این‌ها وب‌سایت خودش را دارد و بخشی از این سایت نیست.</p>

<section id="owned">
<h2>پروژهٔ من</h2>
{% include project-list.html group="owned" %}
</section>

<section id="independent">
<h2>پروژه‌های مستقل</h2>
{% include project-list.html group="independent" %}
</section>
{% assign collaborations = site.data.projects | where: "group", "collaboration" %}
{% if collaborations.size > 0 %}
<section id="collaborations">
<h2>همکاری‌ها</h2>
{% include project-list.html group="collaboration" %}
</section>
{% endif %}

<section id="external">
<h2>منابع بیرونی</h2>
<p>وب‌سایت نهادهای بین‌المللی کوهنوردی، یخ‌نوردی و اسکی کوهستان.</p>
{% include project-list.html group="external" %}
</section>
