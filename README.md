<div align="center">

# `root@you:~#` Terminal Portfolio Theme

A Linux terminal-inspired portfolio theme for developers, DevOps engineers, and open-source enthusiasts. Dark mode. Matrix rain. CRT scanlines. Built to make your work look as cool as you are.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub Pages](https://img.shields.io/badge/Deploy-GitHub%20Pages-blue.svg)](https://pages.github.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#contributing)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-ffdd00?style=flat&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/nomadicmehul)

[Live Demo](https://nomadicmehul.dev) · [Report Bug](https://github.com/nomadicmehul/nomadicmehul.github.io/issues) · [Request Feature](https://github.com/nomadicmehul/nomadicmehul.github.io/issues)

</div>

---

## Updating Content (no code needed)

Add, update or remove speaking events, projects and testimonials without touching code: publish speaking events straight from the **Content Studio**, or fill in a **GitHub issue form** (a workflow validates the change, commits it to `data/*.json`, redeploys the site and closes the issue). Changes are live about a minute or two later; a normal refresh shows them.

### 📅 Speaking events: [Content Studio](https://nomadicmehul.dev/studio.html)

A page on the site for adding, editing and removing speaking events: **calendar date picker**, role chips, topic suggestions from past events, **location autocomplete** (your past places first, then cities worldwide as you type), a **live preview** of the card, duplicate checks, and drafts that survive a reload. **Edit event** lets you search any event, change it and send only what changed, or remove it. Future dates show up as **Upcoming** on the site automatically.

- **Recommended: Connect GitHub** (button at the top; one token for all three studios, see [The GitHub token](#-the-github-token--security)). Choose slide files right on the page; **Publish to site** uploads them to the event's folder, updates `data/speaking.json` in one commit, deletes files nothing links to any more, and waits until the site is live. **Stored file** (last chip under Resources) keeps a file for later, like the original PPTX, notes or raw assets: choose or drop several files at once (each gets its own row); they're saved in the event's `archive/` folder in the repo but never shown or published on the site (the repo is public, so don't store anything private there; uploads are limited to 25 MB). New links must start with `https://`. If the event changed on GitHub after you opened it (another edit, or the bot moving files after a title change), nothing is saved and the page tells you to reload it, so an edit never overwrites newer data.
- **Without a token:** **Add event on GitHub** opens an issue that's already filled in. Drag any slides into it and submit; the workflow does the rest (see *How it works* below).

### 🧪 Workshop & talk demo repos: [Demo Studio](https://nomadicmehul.dev/demo-studio.html)

Creates a separate GitHub repo for a workshop or talk demo, e.g. `github.com/nomadicmehul/2027-kubecon-europe-claude-agents`. Fill in the title, event, type, date (calendar), location, speakers, topics, an About text, links, the event or speaker **poster** and any **files**.

**Recommended: Connect GitHub** (button at the top; same token as the Content Studio, see [The GitHub token](#-the-github-token--security)). Then you pick the poster and files right on the page, and **Create repo & publish** creates the repo from the template, uploads everything in one commit and waits until the README is built. **Update a repo** works the same way (and can see private repos). *Private* needs a token with the full `repo` scope, so it's greyed out with a `public_repo` token. *Disconnect* removes the token.

**Without a token** you finish on GitHub:

1. **Create on GitHub**: opens GitHub's new-repo page with the name and description filled in, from the `event-demo-template` repo. Click *Create repository*; the page notices when it exists.
2. **Add details on GitHub**: opens a filled-in issue in the new repo (if the About text is too long for a link, the details are copied to your clipboard instead: paste them into the issue). Drag in the poster and files, submit. The repo's own workflow writes `event.json`, saves files to `event/`, and generates the top of the README (poster, date, location, links, about, files, gallery). Everything under **## Demo** in the README is yours and never overwritten.
3. *(optional)* **Open in Content Studio**: adds the event to the speaking page with the repo as its code link.

**Update a repo** lists your demo repos (descriptions starting with 🎤), loads the current `event.json`, and sends only what changed. Section 06 then shows the repo itself (a link to it, and whether it's public or private) and keeps its description in step: if you change the title, type, event or date, the new description is saved with your changes when connected, or is ready to copy and paste on GitHub otherwise. A repo that wasn't made from the template (no **Event info** workflow) gets its README section (poster, details, links, files, pictures) written by Demo Studio itself when you save with GitHub connected. Inside each repo there's also an **Event info** issue form, and editing `event.json` by hand re-renders the README.

<details><summary>One-time setup: the template repo</summary>

The template's files live in this repo at [`.github/event-repo-template/`](.github/event-repo-template). To publish them:

1. Create an empty public repo named `event-demo-template` (Demo Studio shows a link when it's missing).
2. Push the folder's contents to it, e.g.
   ```bash
   tmp=$(mktemp -d) && cp -R .github/event-repo-template/. "$tmp" && cd "$tmp" \
     && git init -b main && git add -A && git commit -m "Event demo template" \
     && git remote add origin https://github.com/nomadicmehul/event-demo-template.git && git push -u origin main
   ```
3. In that repo: **Settings → General → ✓ Template repository**.

After changing the template, push the changes on top of its history:
```bash
tmp=$(mktemp -d) && git clone https://github.com/nomadicmehul/event-demo-template.git "$tmp" \
  && rsync -a --delete --exclude .git .github/event-repo-template/ "$tmp"/ && cd "$tmp" \
  && git add -A && git commit -m "Update from the site repo" && git push
```
Repos already created keep their own copy; copy changed files into them by hand if they need the fix.
</details>

### 🔐 The GitHub token & security

All three studios (Content, Demo and Links) use one **classic personal access token with only the `public_repo` scope** ([create one](https://github.com/settings/tokens/new?scopes=public_repo&description=Studios+%28nomadicmehul.dev%29); an expiry date such as 90 days is a good idea).

- **Where it lives:** only in that browser (`localStorage`, or only until the tab closes if you untick *Remember on this device*). It's never committed and only ever sent to `api.github.com`. *Disconnect* removes it from the browser. A saved token is only forgotten when GitHub says it's no longer valid; a network hiccup or GitHub outage keeps it.
- **Revoke any time** at [github.com/settings/tokens](https://github.com/settings/tokens); it stops working immediately. The studios link there, and warn if a token has more scopes than `public_repo`.
- **The repo being public is fine.** The pages contain no secrets. A token only works for repos its owner can write to, and GitHub enforces that on its servers, so someone opening the studios with **their own** token can't publish to this repo (they'd only reach their own repos). The studios also refuse tokens that don't belong to the owner.
- **Issue forms:** only issues opened by the repo owner are processed, here and in every demo repo. Pull requests from forks change nothing unless you merge them.
- **On the pages:** everything from `data/*.json` (including Medium posts) is escaped before it's shown, the studios ignore the token when loaded inside another site's frame, and the site loads no third-party JavaScript.
- **If a token leaks:** revoke it, create a new one, and reconnect.

### 🔗 Link-in-bio: [nomadicmehul.dev/connect](https://nomadicmehul.dev/connect)

One link for every bio (Instagram, X, conference badges, slides). It lists socials, featured links and site pages, plus a **Latest** section that fills itself from the newest talk (or next upcoming one) and the newest Medium post. Edit it in **[Links Studio](https://nomadicmehul.dev/links-studio.html)**: forms for your profile, social icons and link sections, with a live phone preview. Connected with the same GitHub token as the Content Studio, it loads the current file straight from GitHub and **Publish to site** saves and deploys in one click (it refuses if the file was changed on GitHub meanwhile, and links to site pages or `assets/` files are checked first); without a token it copies the result and opens GitHub's editor for you to paste and commit. (Or edit [`data/links.json`](data/links.json) by hand.) A link with no URL isn't shown, so you can park entries until you have the link.

### 👉 Everything else: [MANAGE.md](https://github.com/nomadicmehul/nomadicmehul.github.io/blob/main/MANAGE.md)

One page listing everything on the site: speaking events grouped by **year → month**, projects, testimonials, and **recent activity by month**. Every row has **✏️ Update** and **🗑️ Remove** links that open the right form with the entry already filled in. It's also linked at the top of **Issues → New issue**.

Or open a form directly:

| What | Add new | Update or remove existing |
|------|---------|---------------------------|
| 🎤 Speaking event | [Add speaking event](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new?template=add-speaking-event.yml) | [Update or remove speaking event](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new?template=update-speaking-event.yml) |
| 🚀 Project | [Add project](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new?template=add-project.yml) | [Update or remove project](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new?template=update-project.yml) |
| 💬 Testimonial | [Add testimonial](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new?template=add-testimonial.yml) | [Update or remove testimonial](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new?template=update-testimonial.yml) |
| 📝 Blog posts | Nothing to do: synced from Medium daily. To sync now: **Actions → Sync Medium posts → Run workflow** |

All forms: [Issues → New issue](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new/choose)

**How it works**

1. Open a form (or use the Content Studio), fill it in, click **Submit new issue**
2. Within about a minute, the **Issue form → site data** workflow runs ([Actions tab](https://github.com/nomadicmehul/nomadicmehul.github.io/actions/workflows/issue-to-data.yml))
3. On success, it comments on the issue (links to any saved files, plus the JSON), closes it, and the site redeploys (another minute or two)
4. If something is invalid (bad date, broken URL, duplicate), it comments the errors instead: **edit the issue** to fix them and it re-runs

**Tips**

- Only issues opened by the repo owner are processed; anyone else's submissions are ignored.
- **Files (slides etc.):** drag a PDF or PPTX into the issue. The workflow downloads it into the event's own folder, `assets/events/<year>/<date>-<event-name>/`, so it's served by the site and **opens in a new tab** (GitHub's own attachment links force a download). PowerPoint files open in Office's online viewer. If the event's title or date changes, its files move to the new folder; removing a resource or event deletes its files. Pasting a full URL works too. Files to **keep but not show** (the original PPTX, notes, photos) go in the **Stored files** box (or `archive | ` + dropped files under *Add resources* when updating; several at once is fine): they're saved in the event folder's `archive/` subfolder, which the site never publishes.
- **Topics / Tech:** comma-separated, e.g. `Kubernetes, GKE, AI Agents`.
- **Date:** `YYYY-MM-DD`, or written out (`9 Jun 2026`, `Jun 9th, 2026`, `09.06.2026`), years 2000–2100. The Content Studio has a calendar. Events are placed in date order automatically.
- **Tracking:** every entry has `added` and `updated` dates (YYYY-MM-DD), set automatically on add, update and direct JSON edits. Don't type them yourself.
- **Update or remove:** click the entry's link in [MANAGE.md](https://github.com/nomadicmehul/nomadicmehul.github.io/blob/main/MANAGE.md), then fill in **only the fields that should change**; blank fields keep their current value. Opening the form directly works too: type the title, or a unique part of it. Each type has its own fields, e.g. *New location* and *New topics* for events, *Featured* for projects, *Stars* for testimonials.
- **Add a recording after a talk:** MANAGE.md → find the event → ✏️ Update → Add resources = `video | https://youtube.com/...`
- **Don't see a change?** Deploys take a minute or two: check the [Actions tab](https://github.com/nomadicmehul/nomadicmehul.github.io/actions). After that a normal refresh shows it (the pages always ask the server for fresh data).
- **Broken links:** every Monday a workflow checks all links in `data/*.json` and keeps a **Broken links report** issue up to date (closed automatically once everything is fixed). Run it any time from **Actions → Check links**.

**Setup** (already done for this repo; needed once on a fork)

1. **Settings → Pages → Source:** GitHub Actions.
2. Labels `data:speaking`, `data:project`, `data:testimonial` and `data:edit` are created automatically by **Sync labels** on the first push to `main`. If one ever goes missing, run **Actions → Sync labels**.
3. If `main` has branch protection, allow GitHub Actions to push to it.

## Automation

Everything runs on GitHub Actions; nothing to install.

| Workflow | When | What it does |
|---|---|---|
| **Deploy to GitHub Pages** | Push to `main` (site files or `data/`); pull requests (validation only) | Validates all `data/*.json` (`YYYY-MM-DD` dates matching `year`, resource types, URLs, roles, every linked event file exists inside `assets/`), generates `sitemap.xml` (`lastmod` from git), then publishes only the site files (pages, `data/`, `assets/`, `robots.txt`, `sitemap.xml`, `CNAME`) |
| **Issue form → site data** | Owner opens or edits a form issue | Validates the entry, saves dropped files to the event's folder, stamps `added`/`updated`, commits, regenerates `MANAGE.md`, redeploys, closes the issue (an update that changes nothing is closed as "already up to date") |
| **Refresh MANAGE.md, forms & entry dates** | Direct push to `data/*.json` (incl. Content Studio publishes) | Moves event files into the right folder (e.g. after a title or date change), stamps dates on changed entries, regenerates `MANAGE.md` and the forms, redeploys. A file that can't be downloaded is a warning and retried on the next run |
| **Sync Medium posts** | Daily 06:00 UTC, or manually | Adds new Medium posts to `data/blog.json` and redeploys |
| **Check links** | Mondays 07:00 UTC, or manually | Checks every link in `data/`; keeps one **Broken links report** issue up to date |
| **Sync labels** | Push to `main` touching the forms | Creates the labels the forms need |
| **Auto-assign PRs** | PR opened | Assigns the PR to the repo owner |

The workflows that commit to `main` (issue form, refresh, Medium sync) retry a rejected push up to 3 times, each time redoing their change on the latest `main`, so runs that overlap don't lose each other's work. Dependabot opens a weekly PR when the actions they use have new versions.

Each demo repo made by the Demo Studio has its own **Event info** workflow: it turns an owner's `[event]` issue, or a push to `event.json`, into `event.json`, files in `event/` and the top part of the README.

## What You Get

- **Terminal prompt navigation** — `root@you:~#` with colored segments and blinking cursor
- **Matrix rain background** — animated canvas with falling code characters
- **CRT scanline overlay** — subtle retro terminal aesthetic
- **5 complete pages** — Home (portfolio), Speaking (timeline), Projects (grid), Blog (Medium), Connect (link-in-bio)
- **3 admin tools** — Content Studio (speaking events), Demo Studio (a repo per workshop/talk demo) and Links Studio (the link-in-bio page), all plain pages on the site
- **Fully responsive** — works on desktop, tablet, and mobile
- **Dark mode only** — because terminals don't do light mode
- **Data-driven** — speaking, projects, testimonials and blog posts live in `data/*.json`
- **SEO ready** — Open Graph and Twitter Cards with a designed link-preview image, schema.org ProfilePage data, sitemap, robots.txt
- **Upcoming talks** — events dated today or later automatically show in a "Next up" panel on the home page and an **Upcoming** tab / **Coming up** section (ticket cards with a countdown) on the speaking page
- **Accessible** — skip-to-content, ARIA labels, focus states, reduced motion support
- **Zero dependencies** — pure HTML, CSS, and vanilla JS (no build tools needed)
- **Custom 404 page** — `bash: page_not_found: No such file or directory`

## Quick Start

### Option 1: Use This Template

1. Click **"Use this template"** on GitHub (or fork the repo)
2. Rename to `yourusername.github.io`
3. Replace the personal content in the HTML pages (name, bio, social links, hero, recognition)
4. Update the data in `data/` folder, and point the studios and scripts at your account (see [What to Customize](#what-to-customize))
5. Push — your site is live at `https://yourusername.github.io`

### Option 2: Local Development

```bash
git clone https://github.com/nomadicmehul/nomadicmehul.github.io.git
cd nomadicmehul.github.io

# Serve locally (pick any method)
python3 -m http.server 8000
# or
npx serve .
# or
php -S localhost:8000
```

Open `http://localhost:8000` and start customizing.

## Configuration

### What to Customize

| File | What to Change |
|------|----------------|
| `data/speaking.json` | Your speaking engagements |
| `data/projects.json` | Your open-source projects |
| `data/testimonials.json` | Testimonials from colleagues/mentees |
| `data/roles.json` | Speaking roles and their badge icon/color |
| `data/blog.json` | Auto-synced from Medium by `.github/workflows/sync-medium.yml` (set your feed URL in `.github/scripts/sync_medium.py`) |
| `assets/img/profile.jpg` | Your profile photo |
| `assets/events/` | Files for speaking events, one folder per event: `<year>/<date>-<event-name>/` |
| `assets/favicon.svg` | Your favicon (edit the SVG) |
| `.github/og-card/card.html` | Link-preview image shown on LinkedIn, X, Slack, WhatsApp. Edit, then run `.github/og-card/render.sh` to regenerate `assets/og-image.png` (needs Chrome) |
| `index.html` | Name, hero, about, skills, recognition, social links |
| `speaking.html` | Page title and description |
| `projects.html` | Page title and description |
| `CNAME` | Your custom domain (delete it to use `yourusername.github.io`) |
| `studio.html`, `links-studio.html` (`REPO`, `OWNER`), `demo-studio.html` (`OWNER`) | Your GitHub user and site repo; the studios only accept that owner's token |
| `connect.html` (`PAGE_URL`, canonical and `og:url`) | Your link-in-bio URL |
| `.github/scripts/issue_to_data.py` (`SITE`), `build_manage.py` (`STUDIO_URL`) | Your site's URL, used in issue comments and MANAGE.md |
| `.github/ISSUE_TEMPLATE/config.yml`, this README | Links that point at `nomadicmehul/nomadicmehul.github.io`; replace with your repo |

## Speaking Events Data

All speaking events are managed in `data/speaking.json`. Each event entry renders as a card on both the home page (6 most recent past events) and the speaking page (all events). Events dated today or later are treated as upcoming automatically, no extra field needed: they're listed in the home page's "Next up" panel and in the speaking page's **Upcoming** tab (`speaking.html#upcoming`).

### Event Structure

```json
{
  "year": 2026,
  "date": "2026-03-17",
  "title": "Google Cloud Builders Day in Berlin",
  "location": "Berlin, Germany",
  "role": ["Speaker", "Workshop Facilitator"],
  "topics": ["Google Cloud", "Cloud", "Builders Day"],
  "resources": [
    { "type": "event", "label": "Event Page", "url": "https://cloud.google.com/..." },
    { "type": "slides", "label": "Slide Deck", "url": "assets/events/2026/2026-03-17-google-cloud-builders-day-in-berlin/my-talk.pdf" },
    { "type": "code", "label": "GitHub Repo", "url": "https://github.com/user/repo" }
  ],
  "added": "2026-03-28",
  "updated": "2026-03-30"
}
```

`added` / `updated` are stamped automatically (see [Automation](#automation)); don't edit them by hand. Projects and testimonials have them too.

### Resource Types

Resources render as colored action buttons on each event card. Add only what you have — `"resources": []` is valid.

| Type | Color | Icon | URL Format | Use For |
|------|-------|------|------------|---------|
| `event` | Green | External link | Full URL (`https://...`) | Event page or registration link |
| `slides` | Purple | PowerPoint | `assets/events/...` path or full URL | Slide decks — uploads are saved per event in `assets/events/` |
| `code` | Blue | GitHub | Full URL (`https://github.com/...`) | Source code, repos, demo code |
| `demo` | Cyan | Play | Full URL (`https://...`) | Live demo links, deployed apps |
| `video` | Red | Video | Full URL (`https://youtube.com/...`) | Talk recordings |
| `blog` | Amber | Blog | Full URL (`https://...`) | Blog posts, write-ups |
| `archive` | not shown | Box archive | `assets/events/.../archive/...` path or full URL | Stored files kept for later (original PPTX, notes, raw assets): saved in the event's `archive/` folder, never shown or published on the site, but visible in the public repo |

> **Local files:** a URL starting with `assets/` is a path from the site root (e.g. `assets/events/2026/2026-06-09-my-talk/deck.pdf`). A bare filename resolves to `assets/slides/<filename>` and gets moved into the event's folder on the next push. `.pptx` files open in Office's online viewer.

### Role Types

The `role` field accepts a single string or an array of strings. The list of roles lives in **`data/roles.json`**, the one place to add, rename or recolor a role:

```json
{ "name": "Keynote Speaker", "icon": "fas fa-star", "color": "red" }
```

- `icon`: any FontAwesome 6 class
- `color`: `green`, `amber`, `purple`, `cyan`, `blue`, `red` or `default` (grey)

Both pages render badges from it, and the role checkboxes in the **Add speaking event** and **Update or remove speaking event** issue forms are regenerated from it automatically. Deploy fails if an event uses a role that isn't in `roles.json`.

Current roles: Speaker (green), Event Organizer (amber), Mentor (purple), Panelist (cyan), Workshop Lead and Workshop Facilitator (blue).

### Adding a New Event

The easy way is the [Add speaking event](https://github.com/nomadicmehul/nomadicmehul.github.io/issues/new?template=add-speaking-event.yml) form (see [Updating Content](#updating-content-no-code-needed)). To edit the JSON directly instead:

1. Add the entry to `data/speaking.json`, newest first. For a file, use a GitHub attachment URL, or drop it in `assets/slides/` and use the bare filename
2. Push. The file is moved into `assets/events/<year>/<date>-<event-name>/` (and the URL updated), dates are stamped, `MANAGE.md` is refreshed and the site redeploys automatically

## Projects Data

`data/projects.json` holds the open-source projects:

```json
{
  "title": "Dispatch",
  "description": "AI-powered CLI tool that solves GitHub issues in batch...",
  "icon": "fas fa-bolt",
  "iconColor": "#f59e0b",
  "repo": "https://github.com/nomadicmehul/dispatch",
  "tech": ["Node.js", "AI", "Claude"],
  "featured": true
}
```

- `featured: true` projects appear on the home page; the Projects page shows all of them.
- The **Featured** badge and count only appear when some projects aren't featured (if all are, they'd say nothing).
- With 2 or 4 cards the grid becomes 2×2, so no card sits alone on a row.
- `repo` must be a `https://github.com/...` URL (deploy checks it).

## Project Structure

```
├── index.html              # Main portfolio page
├── speaking.html           # Speaking engagements timeline
├── studio.html             # Content Studio: add/edit/remove speaking events (publish directly, or via a GitHub issue)
├── demo-studio.html        # Demo Studio: create/update a separate GitHub repo per workshop or talk demo
├── projects.html           # Open-source projects grid
├── blog.html               # Medium articles
├── connect.html            # Link-in-bio page (nomadicmehul.dev/connect), from data/links.json
├── links-studio.html       # Links Studio: edit the link-in-bio page with a live preview
├── 404.html                # Custom 404 error page
├── MANAGE.md               # Generated: every entry by year/month with update/remove links
├── CNAME                   # Custom domain (nomadicmehul.dev)
├── robots.txt              # SEO crawling rules (sitemap.xml is generated at deploy time)
├── assets/
│   ├── img/
│   │   └── profile.jpg     # Profile photo
│   ├── events/             # Event files: <year>/<date>-<event-name>/slides.pdf (managed by the workflows)
│   ├── og-image.png        # 1200×630 link-preview image (generated from .github/og-card/)
│   ├── favicon.svg         # Terminal prompt favicon
│   ├── apple-touch-icon.png # 180×180 home-screen icon (iPhone/iPad)
│   └── Mehul_Patel_Resume.pdf
└── data/
    ├── projects.json       # Projects data
    ├── speaking.json       # Speaking events data
    ├── testimonials.json   # Testimonials data
    ├── roles.json          # Speaking roles (badge icon + color)
    ├── links.json          # Link-in-bio page: profile, socials, link sections
    └── blog.json           # Medium posts (auto-synced)
.github/
├── ISSUE_TEMPLATE/         # Add / update-or-remove forms (update forms are generated)
├── event-repo-template/    # Files of the event-demo-template repo used by Demo Studio (not deployed)
├── og-card/                # Source + render script for assets/og-image.png
├── scripts/                # Python behind the workflows (no dependencies)
└── workflows/              # See Automation
```

Each HTML page is self-contained: its CSS and JS are inline, so there is no shared stylesheet or script to keep in sync.

## Features Deep Dive

### Terminal Prompt Logo
The nav displays a colorized Linux root prompt:
- `root` — green (superuser)
- `@` — amber (separator)
- `mehul` — cyan (hostname)
- `:` — grey
- `~` — blue (path)
- `#` — red, blinking (root indicator)
- `█` — green, blinking cursor

### Matrix Rain
The homepage features an animated canvas background with falling characters (`01{}[]<>/\|;:=+-*`). It's off for users who prefer reduced motion, and pauses while the tab is in the background.

### Link Preview & Search
- **Link-preview image:** `assets/og-image.png` (1200×630) is what LinkedIn, X, Slack and WhatsApp show when the site is shared. It's rendered from `.github/og-card/card.html`; after editing it, run `.github/og-card/render.sh`. LinkedIn caches previews, so refresh with its [Post Inspector](https://www.linkedin.com/post-inspector/).
- **Structured data:** the home page has schema.org `ProfilePage` data (name, title, location, skills, recognitions, social profiles) for search engines. Check it with Google's [Rich Results Test](https://search.google.com/test/rich-results).

### Data-Driven Pages
Speaking events, projects, testimonials and blog posts load from JSON files in `data/` via `fetch()`, so serve the site over HTTP (see Local Development) rather than opening the files directly. The pages always revalidate that data (GitHub Pages lets browsers cache files for 10 minutes), so new entries show on a normal refresh right after a deploy. Entries are usually managed through the Content Studio, GitHub issue forms and [MANAGE.md](MANAGE.md); see [Updating Content](#updating-content-no-code-needed).

### Accessibility
- Skip-to-content link on every page
- ARIA labels on navigation and landmarks
- `role="navigation"` and `role="contentinfo"` semantic roles
- Visible focus states (green outline) for keyboard navigation
- Menu and filter buttons announce their state (`aria-expanded`, `aria-pressed`), result counts are read out as they change, and the home page's mobile menu closes with Escape
- `prefers-reduced-motion` support on every page: animations and transitions are switched off, and the testimonial strip stops scrolling (it also pauses while a card has keyboard focus)
- Text colors meet WCAG AA contrast on the dark background; decorative icons are hidden from screen readers
- Semantic `<main>`, `<nav>`, `<footer>` structure

## Deployment

### GitHub Pages (Recommended)
1. Push to your `yourusername.github.io` repo
2. Go to **Settings → Pages**
3. Set **Source** to **GitHub Actions** (used by `.github/workflows/deploy.yml`)
4. Your site is live!

### Netlify
[![Deploy to Netlify](https://www.netlify.com/img/deploy/button.svg)](https://app.netlify.com/start)

Just drag and drop the folder, or connect your GitHub repo.

### Vercel
```bash
npx vercel
```

### Any Static Host
This is pure HTML/CSS/JS — it works everywhere. Just upload the files.

> The content tools (issue forms, Content Studio publishing, MANAGE.md, link checks) run on GitHub Actions and commit to the repo. On another host they still work as long as it redeploys from the repo; only the Content Studio's "wait until live" step watches GitHub Pages' deploy.

## Color Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Terminal Green | `#4ade80` | Primary accent, links, prompts |
| Green Bright | `#86efac` | Hover states |
| Amber | `#fbbf24` | Secondary accent, @ symbol |
| Cyan | `#22d3ee` | Tertiary accent, hostname |
| Red | `#f87171` | Hash symbol, errors |
| Purple | `#c084fc` | Decorative accents |
| Blue | `#60a5fa` | Path, info elements |
| BG Primary | `#0a0e17` | Main background |
| BG Secondary | `#0f1623` | Alternate sections |
| BG Card | `#111827` | Cards |
| Text Primary | `#e2e8f0` | Headings, body text |
| Text Secondary | `#94a3b8` | Descriptions, labels |

## Contributing

Contributions are welcome! Whether it's a bug fix, new feature, or improvement:

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Ideas for Contributions
- Additional page templates (resume, contact form)
- Color scheme variants (amber/gold theme, blue/cyan theme)
- Animation options (typing effect variants, glitch effects)
- Integration with headless CMS
- Internationalization (i18n) support
- Performance optimizations

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details. Use it, fork it, make it yours.

## Support This Project

This theme is free and open source — and it always will be. If it saved you time, helped you land a gig, or you just dig the terminal vibes, consider buying me a coffee. Every cup fuels late-night commits and new features for the community.

<a href="https://buymeacoffee.com/nomadicmehul" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" width="200"></a>

Other ways to support: give this repo a star, share it with a friend, or open a PR with your improvements. Open source runs on community energy.

## Credits

Built by [Mehul Patel](https://github.com/nomadicmehul) with mass-caffeine, vim, and a love for terminals.

Fonts: [Inter](https://rsms.me/inter/) & [JetBrains Mono](https://www.jetbrains.com/lp/mono/)

---

<div align="center">

**If this theme helped you, give it a ⭐ on GitHub!**

`chmod +x life.sh && ./life.sh`

[☕ Buy Me a Coffee](https://buymeacoffee.com/nomadicmehul)

</div>
