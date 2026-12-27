# Social Media Studio for Claude

A bilingual Claude skill for planning campaigns, writing Arabic and English copy, and producing editable social posts for multiple brands.

**[Download the latest skill ZIP](https://github.com/MuhammedAshrafo8o/social-media-studio/releases/latest/download/social-media-studio.zip)** · [Release history](https://github.com/MuhammedAshrafo8o/social-media-studio/releases) · [Report an issue](https://github.com/MuhammedAshrafo8o/social-media-studio/issues)

## Install

Download the linked ZIP and keep it compressed. In Claude, open Customize → Skills, select **+** → **Create skill**, upload the ZIP and enable it. [Claude's installation guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

For updates, check the release history and upload the new skill package. The green Code button downloads the entire development repository.

## التثبيت

[حمّل ملف المهارة](https://github.com/MuhammedAshrafo8o/social-media-studio/releases/latest/download/social-media-studio.zip) دون فك الضغط. افتح قسم المهارات في Claude، واختر إنشاء مهارة، ثم ارفع الملف وفعّل المهارة.

> استخدم Social Media Studio لإعداد حملة إنستغرام لورشة فخار للمبتدئين. اكتب نسختين بالعربية والإنجليزية مع دعوة للحجز عبر رابط الملف الشخصي. لا تضف أسعارًا أو مواعيد غير مؤكدة.

## Try it

> Use Social Media Studio for a pottery class launch. Create three Instagram posts in Arabic and English, a 15-second Reel storyboard and a week of content. Use profile bookings as the goal. Leave prices and dates out.

<img src="examples/ar.png" width="38%" alt="Arabic pottery workshop post with a terracotta bowl"> <img src="examples/en.png" width="38%" alt="English edition of the pottery workshop post">

Fictional Clay Club demonstration • [Arabic HTML](examples/ar.html) · [English HTML](examples/en.html)

## What's included

- [Brand brief](social-media-studio/templates/brief.md) and [content calendar](social-media-studio/templates/calendar.csv)
- Strategy, creative direction, RTL typography, short video planning, performance reporting and quality checks
- Optional [HTML to PNG exporter](social-media-studio/references/production.md) requiring Python, Playwright and a compatible browser. Canva, Figma, image and video production depend on available tools.

## Development

Edit [SKILL.md](social-media-studio/SKILL.md) and related files inside social-media-studio. Run `python package_skill.py` from the repository root with Python 3.10+. Test a bilingual post and a reporting request before tagging a release. Push a new version tag such as `v1.0.1` to publish a ZIP through GitHub Actions. Use a new tag for each release.

Use fictional examples in public issues. Never upload client data, credentials or unpublished campaigns. Licensing is undecided. No general reuse license has been granted.
