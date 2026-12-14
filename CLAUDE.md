# CLAUDE.md - Project Guide

## Project Overview

Personal portfolio website for Mehul Patel — a static HTML/CSS/JS site deployed on GitHub Pages with a terminal/hacker aesthetic theme.

**URL:** https://nomadicmehul.dev (custom domain via `CNAME`; nomadicmehul.github.io redirects here)
**Hosting:** GitHub Pages (no build step)
**Framework:** None — pure vanilla HTML, CSS, JavaScript

## Tech Stack

- **HTML5** — Static pages, no templating engine
- **CSS3** — Custom properties (variables), Grid, Flexbox, animations
- **Vanilla JS** — Fetch API, IntersectionObserver, Canvas (matrix rain)
- **Fonts:** Inter (sans-serif), JetBrains Mono (mono) via Google Fonts
- **Icons:** FontAwesome 6.7.2 via CDN, the same version on every page so the stylesheet is cached after the first page (6.5.1 had no Bluesky icon)
- **No npm/node/build tools** — everything is client-side

## Project Structure

```
/
├── index.html              # Main portfolio page (~2300 lines, self-contained)
├── speaking.html           # Speaking engagements timeline page
├── studio.html             # Content Studio: add/edit/remove speaking events (calendar, live preview) → publishes directly with a token, or opens a pre-filled GitHub issue
├── demo-studio.html        # Demo Studio: create/update a separate repo per workshop/talk demo (see "Demo repos")
├── projects.html           # Open-source projects grid page
├── blog.html               # Medium articles page
├── connect.html            # Link-in-bio page, served at /connect (see "Connect page")
├── links-studio.html       # Links Studio: edit data/links.json with a live preview, publish with the studio token
├── 404.html                # Custom 404 page
├── MANAGE.md               # Generated admin index: all entries by year/month + update/remove links
├── robots.txt              # SEO (sitemap.xml isn't committed: deploy.yml generates it)
│
├── data/
│   ├── speaking.json       # All speaking events (source of truth)
│   ├── projects.json       # Featured projects
│   ├── testimonials.json   # Testimonials
│   ├── links.json          # Link-in-bio page: profile, socials, sections of links
│   ├── roles.json          # Speaking role list (name, icon, color) — single source for pages + forms
│   └── blog.json           # Medium posts — auto-synced, don't hand-edit
│
├── assets/
│   ├── img/profile.jpg     # Profile photo
│   ├── favicon.svg         # SVG favicon (terminal prompt)
│   ├── events/             # Event files, one folder per event: <year>/<date>-<title-slug>/ (managed by event_files.py)
│   ├── og-image.png        # Link-preview image (generated — see below)
│   ├── apple-touch-icon.png # 180×180 home-screen icon (the favicon on the dark background)
│   └── Mehul_Patel_Resume.pdf
│
└── .github/
    ├── ISSUE_TEMPLATE/     # Issue forms: add + update/remove (generated) for speaking events, projects, testimonials
    ├── scripts/            # issue_to_data.py, event_files.py, build_manage.py, stamp_dates.py, sync_medium.py, check_links.py, build_sitemap.py
    ├── workflows/          # deploy.yml, issue-to-data.yml, sync-medium.yml, check-links.yml, edit-forms.yml, labels.yml, auto-assign.yml (assigns new PRs to the repo owner)
    └── dependabot.yml      # weekly version bumps for the actions used by the workflows
```

## Data-Driven Architecture

All dynamic content loads from JSON files via `fetch()` at runtime. The JSON files under `data/` are the **single source of truth** — there is no duplicated inline copy to keep in sync. Because the pages use `fetch()`, they must be served over HTTP (use the local dev server below); opening the raw HTML via `file://` will not load the dynamic content. GitHub Pages sends `Cache-Control: max-age=600`, so every data fetch uses `fetch('data/…', { cache: 'no-cache' })`: the browser revalidates (cheap `304` when unchanged) and a refresh shows new entries right after a deploy instead of up to 10 minutes later.

### speaking.json Structure

```json
{
  "year": 2026,
  "date": "2026-03-17",
  "title": "Event Name",
  "location": "City, Country",
  "role": ["Speaker", "Workshop Facilitator"],
  "topics": ["Topic1", "Topic2"],
  "resources": [
    { "type": "event", "label": "Event Page", "url": "https://event-page.com" },
    { "type": "slides", "label": "Slide Deck", "url": "assets/events/2026/2026-03-17-event-name/my-talk.pdf" },
    { "type": "code", "label": "GitHub Repo", "url": "https://github.com/..." }
  ]
}
```

**Fields:**

| Field | Required | Type | Description |
|-------|----------|------|-------------|
| `year` | Yes | Number | Event year (used for grouping and year filter) |
| `date` | Yes | String | `YYYY-MM-DD` format (displayed on card) |
| `title` | Yes | String | Event name |
| `location` | Yes | String | City, Country |
| `role` | No | String or Array | Your role(s) at the event — renders as badge(s) |
| `topics` | Yes | Array | Topic tags displayed on the card |
| `resources` | Yes | Array | Links and files — renders as colored action buttons |
| `added` / `updated` | Auto | String | `YYYY-MM-DD`, stamped by `stamp_dates.py` — don't set by hand |

### Resource Types

Each resource is an object with `type`, `label`, and `url`.

| Type | Badge Color | Icon | URL Format | Use For |
|------|-------------|------|------------|---------|
| `event` | Green | External link | Full URL (`https://...`) | Link to the event page or registration |
| `slides` | Purple | PowerPoint | `assets/events/...` path or full URL | Slide decks — stored per event in `assets/events/` |
| `code` | Blue | GitHub | Full URL (`https://github.com/...`) | Source code, GitHub repos, demos |
| `demo` | Cyan | Play circle | Full URL (`https://...`) | Live demo links, deployed apps |
| `video` | Red | Video | Full URL (`https://youtube.com/...`) | Talk recordings, YouTube links |
| `blog` | Amber | Blog | Full URL (`https://...`) | Blog posts, write-ups, Medium articles |
| `archive` | — (never shown) | Box archive | `assets/events/.../archive/...` path or full URL | **Stored files**: originals (e.g. the editable PPTX), notes, raw assets kept for later. Saved in the event folder's `archive/` subfolder, filtered out by `renderResources()` on both pages, and left out of `_site` by deploy, so they're not reachable on nomadicmehul.dev. The repo is public, so they *are* visible on github.com |

**URL resolution** (`resolveUrl()` in `speaking.html` and `index.html`): full URLs are used as-is; a URL starting with `assets/` is a path from the site root; a bare filename resolves to `assets/slides/<name>` (legacy). `.pptx`/`.ppt` links open in Office's online viewer, since browsers can only download them.

**Event files** (`.github/scripts/event_files.py`): every local file belongs in `assets/events/<year>/<date>-<title-slug>/` (slug ≤ 60 chars). `organize()` downloads GitHub issue attachments (`github.com/user-attachments/...`, which GitHub serves with `Content-Disposition: attachment`, i.e. they download instead of opening) and copies local files whose folder no longer matches (title/date changed); `prune()` deletes files no event links to any more. `dest_for()` puts `archive` resources (stored files) in the folder's `archive/` subfolder (the Studio's publish does the same); deploy's staging step deletes `assets/events/*/*/archive/` from `_site`, and the add form has a **Stored files** box (`stored_files()`), while `archive | ` lines work in *Add resources* (a dropped file's name becomes the label; more files dropped on the lines below an `archive |` line each become a stored file). Dropped images arrive as `<img alt=… src=…>`, which `form_url()`/`file_name()` read too, and an extensionless image download is named after the stored file's label. In the Studio a stored-file row takes several files at once (`setFiles()`: one row per file). `issue-to-data.yml` runs it per submission (a failed download is reported on the issue) and `edit-forms.yml` runs it over all events after a direct push (a failed download is only a `::warning::`: the URL is kept and retried next run, so it doesn't block stamping for later pushes). Local paths must stay inside `assets/` (`is_safe()`: no `..`, nothing resolving outside); `issue_to_data.py`, `organize()`, deploy and `check_links.py` all reject others. Deploy fails if a linked local file is missing. The Studio's `slug()` mirrors the Python one to show the folder; `clean_name()` (file names) is the same algorithm as `cleanName()` in both studios and `clean_name()` in the demo repos' `event_info.py`.

**Example with all resource types:**
```json
{
  "resources": [
    { "type": "event", "label": "Event Page", "url": "https://conf.example.com" },
    { "type": "slides", "label": "Slide Deck", "url": "my-talk-2026.pdf" },
    { "type": "code", "label": "GitHub Repo", "url": "https://github.com/user/repo" },
    { "type": "demo", "label": "Live Demo", "url": "https://demo.example.com" },
    { "type": "video", "label": "Recording", "url": "https://youtube.com/watch?v=..." },
    { "type": "blog", "label": "Blog Post", "url": "https://medium.com/@user/post" }
  ]
}
```

### Role Types

The `role` field accepts a single string or an array of strings. The list of roles lives in **`data/roles.json`**, the one place to add, rename or recolor a role:

```json
{ "name": "Keynote Speaker", "icon": "fas fa-star", "color": "red" }
```

- `icon`: any FontAwesome 6 class
- `color`: `green`, `amber`, `purple`, `cyan`, `blue`, `red` or `default` (grey)

Both pages render badges from it, and the role checkboxes in the **Add speaking event** and **Update or remove speaking event** issue forms are regenerated from it automatically. Deploy fails if an event uses a role that isn't in `roles.json`.

Current roles: Speaker (green), Event Organizer (amber), Mentor (purple), Panelist (cyan), Workshop Lead and Workshop Facilitator (blue).

### projects.json Structure

`featured: true` projects show on the home page. On the Projects page the Featured badge/count only appear when some projects are *not* featured. 2 or 4 cards lay out as a 2×2 grid instead of leaving one card alone on a row.

```json
{
  "title": "Project Name",
  "description": "Description",
  "icon": "fas fa-cloud",
  "iconColor": "#0078d4",
  "repo": "https://github.com/...",
  "tech": ["Azure", "Python"],
  "featured": true
}
```

## Updating Content via GitHub Issues (recommended)

**Content Studio** (`studio.html`, noindex, not in the nav) is the friendliest path for speaking events: calendar, role chips, topic suggestions, location autocomplete (past locations, then cities from the free no-key Open-Meteo geocoding API, with country names mapped to the spelling already in speaking.json via `COUNTRY_NAMES`), live card preview, edit-with-diff and remove. It opens `/issues/new?labels=…&title=…&body=…` with a body in the same `### Label` format the issue forms produce (issue-form URL pre-fill only covers text fields, so roles couldn't be pre-filled). Resources go in an `Add resources` section as `type | label | url` lines (also accepted by the add form); a file upload is a `slides | ` line, listed last, that the owner drops the file onto. `parse_form()` strips `<!-- -->` hint comments, and a bare link on a line after an empty `type |` line attaches to it.

With **Connect GitHub** (classic `public_repo` token in `localStorage` key `studio-github-token`, shared with Demo Studio and Links Studio) the Studio skips the issue: `publish()` reads `data/speaking.json` from `main` via the contents API, applies the add/update/remove the way `issue_to_data.py` would (newest-first sort, `role` defaults to Speaker, files to `assets/events/<year>/<date>-<slug>/`, unreferenced event files deleted), and writes everything in one Git Data API commit to `main`. That push triggers `edit-forms.yml` (dates, MANAGE.md, moving files after a title/date change) and `deploy.yml`, whose run for the commit the page waits on. `JSON.stringify(data, null, 2) + "\n"` matches Python's `json.dumps(indent=2, ensure_ascii=False)` byte for byte. An **update** applies only the fields changed in the form (resources only if they changed) and refuses if GitHub's copy of the event differs from the one the form started from (ignoring `added`/`updated`), e.g. the deployed speaking.json was still old or the bot moved files after a title change; the list is then reloaded from the API, as it is after every publish. New links must be `https://` (bare domains like `www.devopsdays.org` used to pass as local files); local paths are only accepted when the event already links them. If `main` moved before the ref update (not a fast forward), the commit is replayed once on top, but only when the new commits touch none of its paths. API calls use `cache: 'no-store'` in all three studios.

Or open a new issue and pick an **Add …** or **Update or remove …** form for speaking events, projects or testimonials (labels `data:speaking`, `data:project`, `data:testimonial`, `data:edit` are created by `labels.yml`). On submit, `.github/workflows/issue-to-data.yml`:

1. Parses the form with `.github/scripts/issue_to_data.py` and validates it (dates, URLs, duplicates: speaking title + date, project repo, testimonial quote, also when an update renames onto another entry)
2. Commits the change to the matching `data/*.json` file on `main` (speaking events are kept sorted newest-first by `date`); if the data already matches (an update that changes nothing), it comments "already up to date" and closes the issue without a commit
3. Triggers `deploy.yml`, comments the added JSON on the issue, and closes it

If validation fails, the errors are posted on the issue — edit the issue and it re-runs. Only issues opened by the repo **owner** are processed (`author_association == OWNER` and the event's sender is the owner). Files dragged into the issue are saved to the event's folder (see Event files above). Dates accept `YYYY-MM-DD` or written-out forms (`9 Jun 2026`, `Jun 9th, 2026`, `09.06.2026`; see `parse_date()`), years 2000–2100.

**`MANAGE.md`** (repo root, linked from the issue-template chooser) is the admin index: all entries, with speaking events grouped by year → month, recent activity by month, and per-entry **Update / Remove** links. Those links open `update-*.yml` with the `entry` text field pre-filled via URL query params (`?template=…&entry=<label>`); labels come from `entry_labels()` in `issue_to_data.py` (speaking: `Title (YYYY-MM-DD)`). Typed values also match: exact title, or a unique substring.

`MANAGE.md`, the `update-*.yml` forms (each type's own fields from `TYPES[...]["edit_inputs"]`; blank = keep) and the role checkboxes in `add-speaking-event.yml` are **generated** by `.github/scripts/build_manage.py`. Don't hand-edit them.

**Entry dates:** every speaking event, project and testimonial has `added` and `updated` (`YYYY-MM-DD`), maintained by `.github/scripts/stamp_dates.py` (it compares with the previous commit; `--backfill` rebuilds them from git history). Entries are identified by speaking: title + date (a recurring meetup can share a title within a year), project: repo, testimonial: quote. A changed title or date looks like a new entry to the comparison, which is fine: `added` is only set when missing, so it's kept and `updated` becomes today. Entries missing either date get them filled in on the next run.

Both are run in the same commit by `issue-to-data.yml`, and by `edit-forms.yml` when `data/*.json` is pushed directly (which also redeploys).

## Demo repos (Demo Studio)

`demo-studio.html` makes one public repo per workshop/talk demo, from the template repo **`nomadicmehul/event-demo-template`**, whose files live here in `.github/event-repo-template/` (not deployed: Pages skips dotfiles). Changing the template means pushing that folder to the template repo again (see README → Demo Studio → One-time setup); existing demo repos keep their copy.

- **Create:** `github.com/new?template_owner=…&template_name=event-demo-template&name=…&description=…&visibility=…` (documented URL params). The suggested name is `suggestedRepo()`: event + title words with nothing said twice (if one contains the other, only the longer; otherwise title words already in the event are dropped, numbers kept), prefixed with the year unless the event already has one, ≤ 60 chars. `description()` likewise leaves out the event when the title already contains it. The description starts with `🎤 `; that's how "Update a repo" tells demo repos apart (`/users/nomadicmehul/repos`, unauthenticated, 60 req/h). The page polls `/repos/…` until the repo exists, then step 2 opens `/<repo>/issues/new?title=[event] …&body=…`.
- **In each demo repo:** `.github/workflows/event-info.yml` runs `.github/scripts/event_info.py` on owner-opened issues titled `[event]…` (labels can't be used: the repo has none yet), on pushes to `event.json` (re-render only), and never in the template itself (`repository.is_template`). It writes `event.json`, downloads dropped files to `event/` (poster as `event/poster.*`), rewrites only the README between `<!-- event:start` and `<!-- event:end -->`, comments and closes. Blank field = keep, `-` = clear; `Files` lists `event/` paths to keep plus new drops, and unlisted files are deleted. A failed download is retried with the job token only for github.com issue attachments (`needs_token()`), never for other hosts.
- **Update:** loads `event.json` via the contents API (`Accept: application/vnd.github.raw+json`) and sends only changed fields. Section 06 (Repository) then shows the picked repo instead of the name/visibility inputs: a link to it and its visibility (read-only; renaming and visibility live in its Settings), plus its description. `descPlan()` offers a new `description()` when the title, type, event or date changed, or the description lacks the 🎤 mark (the repo wouldn't be listed). With a token that may edit the repo (a `public_repo` token can't edit a private one) it's saved via `PATCH /repos/…` as its own step, ticked by default (a description-only change skips the commit and README wait); otherwise there's a copy button, since an issue can't change the description. The 00 bar keeps only what's being edited + *Change*.
- **Repos without the workflow** (an existing repo picked via *Show all my repos*, not made from the template): `loadSelfReadme()` sees no `.github/workflows/event-info.yml`, so with a token the page writes the README section itself, in the same commit as event.json, and skips the workflow wait. `readmeBlock()` + `mergeReadme()` are a copy of `render()` + `write_readme()` in `event_info.py` (same bytes, only the start-marker comment differs; keep them in sync): the section replaces the one between the markers, or goes on top. A README that's out of date counts as a change (`~ README`), so picking such a repo and saving fixes it. Without a token an issue can't update such a repo (no workflow), so *Save on GitHub* is disabled and 06 says to connect. (Adding the workflow file itself would need a token with the `workflow` scope.)
- **Without a token:** to save the 60 req/h budget, the repo name is checked only when you leave the name/title/event/date field, and after "Create on GitHub" the page polls `/repos/…` at most 8 times, 15 s apart. A step-2 issue URL over ~7000 characters (long About) would be refused by GitHub, so the body is copied to the clipboard and the issue opens with a "paste here" line instead.
- **Connect GitHub (optional, recommended):** a classic token with `public_repo` (checked via `/user` and `X-OAuth-Scopes`), kept in `localStorage`/`sessionStorage` under `studio-github-token` (shared with the Content Studio; the old `demo-studio-token` key is migrated on load). Then files are picked on the page and nothing goes through an issue: `POST /repos/…/event-demo-template/generate`, wait for `git/ref/heads/main`, then one Git Data API commit (`plan()` builds event.json the same way `event_info.py` does, plus blobs for new files and `sha: null` entries for deleted ones). That push changes `event.json`, so the repo's workflow renders the README; the page waits for the `event-info.yml` run with `actions/runs?head_sha=` (and says so if none starts within a minute). The poster's path is reserved before other files are placed, so a file named `poster.png` can't overwrite it. **Private** is disabled when the token has only `public_repo` (`/generate` needs `repo` for a private repo). `cleanName()` mirrors `clean_name()` in `event_info.py`.
- **Step 3** links to `studio.html?new=1&title=&date=&location=&topics=&event=&code=`, which `prefill()` in studio.html turns into a new speaking event.
- `LINK_TYPES` (Python) and `LINKS` (page), and the location autocomplete code in both studios, are kept in sync by hand.

## Connect page (link-in-bio)

`connect.html` replaces bio.link (edit it in **Links Studio**, below): GitHub Pages serves it at **nomadicmehul.dev/connect** (extensionless), and it's kept at the root so `data/` and `assets/` paths work and `deploy.yml`'s `*.html` path filter catches it. The home page's **All Links** button points here. Everything comes from `data/links.json`:

```json
{
  "profile": { "name": "…", "handle": "nomadicmehul", "tagline": "…", "bio": "…", "avatar": "assets/img/profile.jpg" },
  "socials": [ { "label": "Bluesky", "url": "https://bsky.app/profile/…" } ],
  "sections": [
    { "title": "Featured", "links": [
      { "label": "CloudCaptain", "description": "Learn DevOps and cloud", "url": "https://cloudcaptain.io/", "icon": "fas fa-anchor", "highlight": true },
      { "auto": "next-talk" },
      { "auto": "latest-post" }
    ] }
  ]
}
```

- `url`: `https://`, `mailto:`, `assets/…` or a site page (`speaking.html`, `index.html#about`); the page's `safeUrl()` allows exactly these. An **empty url hides the entry** (placeholders waiting for a link); `"hidden": true` hides one that has a url.
- `icon` is optional: `BRANDS` in `connect.html` guesses icon + hover color from the domain (GitHub, LinkedIn, X, YouTube, Bluesky, Spotify, Apple Podcasts, Telegram, Discord, topmate, …), falling back to a link icon. Socials only use the guess unless `icon` is set.
- `auto` cards: `next-talk` (soonest upcoming event from speaking.json, else the latest past one; links to `speaking.html`) and `latest-post` (newest in blog.json, with thumbnail). A card is dropped if its data fails to load.
- **Links Studio** (`links-studio.html`, noindex, linked from both studios): forms for profile, socials (quick-add chips per platform with the profile-URL prefix filled in) and sections (add/move/hide/highlight links, move a link across sections with ↑/↓ at the ends, icon picker, `auto` cards), with `connect.html?preview` in a phone-sized frame as the live preview: the studio `postMessage`s the draft JSON, and in preview mode connect.html renders that instead of fetching, accepts messages only from its same-origin parent, and doesn't navigate on link clicks. `serialize()` writes the same bytes as the file's `json.dumps(indent=2, ensure_ascii=False)` format, so "no changes" is an exact comparison; keys the studio doesn't edit (added by hand) are kept, written after its own, and `auto` cards can be hidden too. With the studio token, the page loads `data/links.json` from `main` via the contents API (not the deployed copy, which lags or stays old after a failed deploy), and **Publish** PUTs it back (refusing if the file changed on GitHub since the page loaded) and waits for `deploy.yml`; without one, it starts from the deployed copy, copies the JSON and opens GitHub's web editor. Links to site pages must be one of `index`, `speaking`, `projects`, `blog`, `connect` `.html` (optional `#anchor`), and `assets/…` paths are checked with a HEAD request. Unsaved edits are kept in `localStorage` (`links-studio-draft-v1`) as `{ base, output }`; if `base` (the file the draft started from) no longer matches, the page asks whether to keep or discard the draft. Its `BRANDS` icon list is a copy of connect.html's: keep them in sync by hand.
- **Loading fast:** an inline script at the top of `<head>` starts `links.json`, `speaking.json` and `blog.json` in parallel (`window.EARLY`, used by `fetchJson()`), before the stylesheets; in `?preview` links.json is skipped. Until links.json arrives `#app` shows a skeleton with the page's shape (`.sk`, `aria-busy`), not a bare "loading" line.
- Section titles render as `$ ls ~/<title-slug>`. The share button uses the native share sheet, or copies `https://nomadicmehul.dev/connect`.
- `deploy.yml` validates links.json (labels, URL forms, local files/pages exist, `auto` values) and `check_links.py` checks its web links and files.
- **connect.nomadicmehul.dev** isn't possible from this repo (Pages allows one custom domain per repo); it would need a separate repo with that `CNAME` redirecting to /connect.

## Link Checking

`.github/workflows/check-links.yml` runs `.github/scripts/check_links.py` every Monday (or manually). It checks every URL in `data/*.json` (links.json: only web links and `assets/` files) plus local event files, and keeps one open **Broken links report** issue updated, closing it once all links work. Only 404/410, unresolvable domains and missing event files count as broken; bot-blocking responses (403/429/timeouts) are listed as "couldn't verify".

## Blog (Medium)

Browsers can't read Medium's RSS directly (no CORS) and the `rss2json` proxy is behind a Cloudflare challenge, so `.github/workflows/sync-medium.yml` fetches the feed daily (06:00 UTC, or run it manually) and merges it into `data/blog.json`, which `blog.html` and the home page read. Medium's feed only holds the latest ~10 posts; older ones are kept because the sync merges by link.

Commits made by workflows with `GITHUB_TOKEN` don't trigger other workflows, so both data workflows start `deploy.yml` explicitly via `gh workflow run`.

**Workflows that push to `main`** (`issue-to-data.yml`, `edit-forms.yml`, `sync-medium.yml`) can overlap with each other and with Studio publishes. Each pushes in a loop of up to 3 tries: on rejection it fetches, resets to `origin/main` and redoes its whole change (parse/organize, stamp, build) on the new main, rather than rebasing, which would conflict on the JSON both sides changed. Concurrency groups are job-level and narrow on purpose (per issue for issue-to-data; none for edit-forms; `sync-medium`), because GitHub keeps only one *pending* run per group and cancels the rest, which would silently drop submissions. Every job has a `timeout-minutes`.

## Adding a New Speaking Event (manually)

1. (Optional) Drop any slide deck into `assets/slides/` and use its bare filename; on push, `edit-forms.yml` moves it into `assets/events/<year>/<date>-<title>/` and rewrites the URL
2. Add the entry to `data/speaking.json`, newest first (don't add `added`/`updated`; they're stamped on push):
   ```json
   {
     "year": 2026,
     "date": "2026-06-15",
     "title": "My New Talk",
     "location": "City, Country",
     "role": ["Speaker"],
     "topics": ["Topic1", "Topic2"],
     "resources": [
       { "type": "event", "label": "Event Page", "url": "https://event-link.com" },
       { "type": "slides", "label": "Slide Deck", "url": "my-talk.pdf" },
       { "type": "code", "label": "GitHub Repo", "url": "https://github.com/user/repo" }
     ]
   }
   ```
3. Events dated today or later (visitor's local date) are **upcoming** automatically, no field needed: the home page lists up to 3 in a `$ ls ~/talks --upcoming` panel above its 6 most recent past events; the speaking page gets an **Upcoming** tab (`speaking.html#upcoming`) and, under All Years, a **Coming up** section of ticket cards with a countdown, soonest first (picking a single year shows that year's events as normal cards with an Upcoming badge).
4. Only add the resources you have — empty `"resources": []` is fine too.

## Color Palette (Terminal Theme)

| Token | Color | Usage |
|-------|-------|-------|
| `--term-green` | `#4ade80` | Primary accent, links, Speaker badge |
| `--term-amber` | `#fbbf24` | Dates, Organizer badge, blog links |
| `--term-cyan` | `#22d3ee` | Panelist badge, demo links |
| `--term-red` | `#f87171` | Video links |
| `--term-purple` | `#c084fc` | Mentor badge, slides links |
| `--term-blue` | `#60a5fa` | Workshop badge, code links |
| `--bg-primary` | `#0a0e17` | Page background |
| `--bg-card` | `#111827` | Card background |

## Important Notes

- **No build step** — edit HTML/CSS/JS directly, push, and GitHub Pages serves it
- **Single source of truth** — content lives only in the `data/*.json` files; edit those and the pages pick it up via `fetch()`. There is no inline duplicate to update.
- **Link-preview image** — `assets/og-image.png` (1200×630) is rendered from `.github/og-card/card.html` by `.github/og-card/render.sh` (headless Chrome). All pages' `og:image`/`twitter:image` point at it. When titles, recognitions or headline stats change, update `card.html` and re-run the script; LinkedIn caches previews, so refresh with its Post Inspector.
- **Self-contained pages** — each HTML file carries its own inline CSS and JS (matrix rain, nav, etc.); there is no shared stylesheet/script. Personal content (hero, about, skills, Awards & Community Roles, ticker, social links) is hardcoded in `index.html`.
- **Deploys via GitHub Actions** (Pages source = GitHub Actions), so no Jekyll runs and `.nojekyll` isn't needed. `upload-pages-artifact` v4+ skips dotfiles, so don't rely on any dotfile being served.
- **What gets published:** `deploy.yml` stages `_site/` with only `*.html`, `data/`, `assets/`, `robots.txt`, `CNAME` and a generated `sitemap.xml`, so README/CLAUDE/MANAGE.md aren't served. A new top-level file the site needs (e.g. `.well-known/`, a favicon at the root) must be added to that staging step.
- **sitemap.xml** is generated at deploy by `.github/scripts/build_sitemap.py` (checkout with `fetch-depth: 0`): `lastmod` per page = latest commit touching the page or the data it renders. A new public page goes into its `PAGES` list.
- **Pull requests** run the deploy workflow's validation (and the `_site` staging) but don't upload or deploy; PR runs use their own concurrency group so they never cancel a production deploy. `pages: write` / `id-token: write` are granted only to the deploy job.
- **Hover prerender:** the public pages (index, speaking, projects, blog, connect, 404) carry an inline `<script type="speculationrules">` (configuration, not code) that lets Chrome/Edge prerender a same-site page while the pointer rests on its link (`eagerness: moderate`), except `/assets/*` and the studios. Other browsers ignore it.
- **Local dev** — Run `python3 -m http.server 8080` from project root and open `http://localhost:8080`

## Security notes

- **Escape everything rendered from `data/*.json`.** Pages build HTML with template strings + `innerHTML`, so every data field goes through `esc()` and every data URL through `safeUrl()` (only `http(s)://` or `assets/…`). `blog.json` is generated from Medium's RSS: an article that quotes HTML code would otherwise become live HTML on the site, i.e. script running on the same origin as the studios' GitHub token.
- **Studio token** (`localStorage` `studio-github-token`, shared by all three studios: Content, Demo, Links): never committed or sent anywhere but api.github.com; ignored when the page is framed; the banner warns if it has scopes beyond `public_repo` and links to github.com/settings/tokens to revoke. *Disconnect* only removes it from the browser. A saved token is dropped on load only when GitHub says it's invalid (401, another account, or no `public_repo`/`repo` scope, matched exactly in `X-OAuth-Scopes`); a network or GitHub error keeps it. Error notes are rendered as HTML only when the page built them (`err.html`), never from GitHub's messages.
- Pages load no third-party JavaScript (only Google Fonts / FontAwesome CSS); keep it that way, since any script on the origin can read the token.
- Issue workflows only act on issues whose author is the repo **owner**; issue bodies reach scripts through env vars, never `${{ }}` inside `run:`.

## Commit Messages

- Do **not** add `Co-Authored-By` or any Claude/AI attribution lines to commit messages.

## Branches

- `main` — Production (deployed to GitHub Pages on every push)
- Work on a feature branch and open a PR; PRs are auto-assigned to the repo owner
