# Social Media Studio for Claude

A bilingual Claude skill for planning campaigns, writing Arabic and English copy, and producing editable social posts for multiple brands.

**[Download the latest skill ZIP](https://github.com/MuhammedAshrafo8o/social-media-studio/releases/latest/download/social-media-studio.zip)** · [Release history](https://github.com/MuhammedAshrafo8o/social-media-studio/releases) · [Report an issue](https://github.com/MuhammedAshrafo8o/social-media-studio/issues)

[![Download latest Claude ZIP • تحميل المهارة](https://img.shields.io/badge/Download_Claude_skill-ZIP-087f5b?style=for-the-badge)](https://github.com/MuhammedAshrafo8o/social-media-studio/releases/latest/download/social-media-studio.zip)

## Claude Code · One command

Inside Claude Code, paste this command. Use one installation method to avoid duplicates.

```text
/plugin install social-media-studio --marketplace MuhammedAshrafo8o/social-media-studio
```

From a terminal with a current Claude Code CLI and Git installed, use this equivalent.

```sh
claude plugin install social-media-studio --marketplace MuhammedAshrafo8o/social-media-studio
```

Start a new session and ask for a bilingual Instagram post. Verify installation in a terminal with `claude plugin details social-media-studio`. The inventory should show one skill.

**Optional automatic updates** — Run `/plugin`, open **Marketplaces**, choose **social-media-studio-market** and enable **Auto-update**. Turn it off in the same menu. Updates follow the marketplace on the default branch. Restart Claude Code to load updates. [Claude Code update guide](https://code.claude.com/docs/en/plugins/install#keep-plugins-updated)

For manual updates run these terminal commands in order.

```sh
claude plugin marketplace update social-media-studio-market
claude plugin update social-media-studio@social-media-studio-market
```

### Copy this prompt into Claude Code

> Install Social Media Studio from https://github.com/MuhammedAshrafo8o/social-media-studio using Claude Code's plugin manager at user scope. Check for an existing installation first. Verify that the plugin exposes one skill, report its version and show me how to enable automatic updates.

## Claude.ai · ZIP upload

Download the linked ZIP and keep it compressed. In Claude, open Customize → Skills, select **+** → **Create skill**, upload the ZIP and enable it. [Claude's installation guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

For updates, check the release history and upload the new skill package. The green Code button downloads the entire development repository.

## التثبيت

**داخل Claude Code** الصق أمر التثبيت التالي مرة واحدة ثم افتح جلسة جديدة.

```text
/plugin install social-media-studio --marketplace MuhammedAshrafo8o/social-media-studio
```

لتفعيل التحديث التلقائي، اكتب `/plugin` وافتح **Marketplaces** ثم اختر **social-media-studio-market** وفعّل **Auto-update**. يمكنك إيقافه من القائمة نفسها. أعد تشغيل Claude Code لتحميل التحديث. للتحديث اليدوي استخدم الأمرين في قسم التحديث أعلاه.

**نص جاهز لنسخه داخل Claude Code**

> تحقّق أولًا مما إذا كانت مهارة Social Media Studio مثبّتة. ثبّتها لحسابي من https://github.com/MuhammedAshrafo8o/social-media-studio باستخدام مدير الإضافات. تأكّد من ظهور مهارة واحدة، وأخبرني برقم الإصدار وكيفية تفعيل التحديث التلقائي.

**على Claude.ai** استخدم ملف ZIP، وكرّر رفعه عند صدور تحديث.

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

## Commercial design in 1.2

- [Arabic and English type pairings, palettes and contrast repair](social-media-studio/references/type-color.md)
- [Photography plans, ad concepts and image prompts](social-media-studio/references/commercial.md) for fragrance, property, restaurants and cars
- [Four creative studies with original exercises](social-media-studio/references/library.md)
- [Critique and revision workflow](social-media-studio/references/critique.md)

Try “Create a bilingual fragrance campaign for a fictional label. Compare two visual concepts, choose one, design a 4:5 cover, then inspect and correct the rendered result. Include the photography prompt.”

Automatic color repair applies to simple HTML masters using the documented tokens. Broader revisions depend on Claude's access to the artwork and editing tools. Fonts and third-party images are not included.

## Design workflow in 1.1

[Design guide](social-media-studio/references/design.md) · [Master brief](social-media-studio/templates/master.md) · [Card planner](social-media-studio/templates/cards.csv)

Try “Design a four-card beginner pottery carousel in Arabic and English. Show how clay becomes a bowl. Give me editable layouts, localized alt text and a preview for each language.”

Run `python social-media-studio/scripts/proof.py preview.html examples/ar.png examples/en.png` from this repository to compare the sample posts offline. Open the HTML and select an image for full size. The file embeds a copy of every image. Keep private work out of public repositories.

### Design research

The visual concept exercise draws on [Anthropic Canvas Design](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md). The reusable layout approach was informed by [Design and Templates](https://github.com/social-media-skills/skills/blob/main/skills/design-and-templates/SKILL.md). The editable card sequence and review workflow were inspired by [moihars Carousel](https://github.com/moihars/carousel-skill/blob/main/SKILL.md). These are references only. No additional skills are required.

## Development

For Claude Code releases, increment the version in `social-media-studio/.claude-plugin/plugin.json` before pushing the matching tag. Run `claude plugin validate .` and `claude plugin validate ./social-media-studio` first. The ZIP builder excludes plugin metadata.

Edit [SKILL.md](social-media-studio/SKILL.md) and related files inside social-media-studio. Run `python package_skill.py` from the repository root with Python 3.10+. Test a bilingual post and a reporting request before tagging a release. Push a new version tag such as `v1.0.1` to publish a ZIP through GitHub Actions. Use a new tag for each release.

Use fictional examples in public issues. Never upload client data, credentials or unpublished campaigns. Licensing is undecided. No general reuse license has been granted.
