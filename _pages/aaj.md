---
layout: default
title: آمریکن آلپاین ژورنال | ترجمه‌های فارسی AAJ ۲۰۲۶
description: "ترجمه‌های فارسی گزارش‌های صعود و اکسپدیشن American Alpine Journal ۲۰۲۶؛ فهرست جدا از یادداشت‌های شخصی، با لینک به اصل انگلیسی و اعتبار عکس‌ها."
permalink: /aaj/
lang: fa-IR
dir_attr: rtl
body_class: aaj-hub
last_modified_at: 2026-12-10
---

{% assign aaj_host = site.data.aaj_media_host.base_url | default: "https://alpinschool.github.io/aaj-media" | strip %}

<h1>آمریکن آلپاین ژورنال</h1>

<aside class="library-attribution aaj-rights" role="note">
  <p>ترجمه‌های این بخش با اجازهٔ دارندگان حقوق، بنا بر اعلام مالک سایت، منتشر شده‌اند. متون و عکس‌های اصلی © <span dir="ltr" lang="en">American Alpine Club</span> / نویسندگان مربوط هستند. هیچ مجوزی فراتر از آن ادعا یا اختراع نشده است. اصل هر گزارش در <span dir="ltr" lang="en">American Alpine Journal</span> لینک شده است. میزبان عکس‌ها: <a href="{{ aaj_host }}/" rel="noopener"><span dir="ltr">{{ aaj_host }}</span></a>{% if site.data.aaj_media_host.repo %} (<span dir="ltr">{{ site.data.aaj_media_host.repo }}</span>){% endif %}.</p>
</aside>

<p>این فهرست جدا از <a href="{{ '/notes/' | relative_url }}">یادداشت‌ها</a> نگه داشته می‌شود تا جریان یادداشت‌های شخصی را شلوغ نکند. مرتب‌سازی بر اساس عنوان است؛ می‌توانید با منطقه یا برچسب هم فیلتر کنید.</p>

{% include hub-filter.html toolname="filter_aaj" tooldescription="Filter AAJ translations by title or summary text." %}

{% assign aaj_posts = site.aaj | sort: "title" %}
<p class="aaj-hub-count">تعداد گزارش‌ها: {{ aaj_posts.size }}</p>

<ol class="note-list aaj-list" data-hub-list>
  {% for post in aaj_posts %}
  <li class="note-list-item" data-hub-item>
    <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
    {% if post.description %}<p class="note-summary">{{ post.description }}</p>{% endif %}
    {% if post.region or post.tags %}
    <p class="note-meta">
      {% if post.region %}<span class="aaj-region">{{ post.region }}</span>{% endif %}
      {% if post.tags %}
        {% for tag in post.tags %}
          {% unless tag == 'aaj' %}<span class="aaj-tag">{{ tag }}</span>{% endunless %}
        {% endfor %}
      {% endif %}
    </p>
    {% endif %}
  </li>
  {% endfor %}
</ol>

<p>بازگشت به <a href="{{ '/notes/' | relative_url }}">یادداشت‌ها</a>.</p>
