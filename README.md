# 4th Edition Muster

An army builder, a learn-to-play guide, unit datasheets and a rules reference for
Warhammer 40,000 4th edition, built on a body of knowledge (BOK) extracted from
the 3rd and 4th edition books.

It is a static page: one HTML file, one script, and data files. There is no
framework, no build step for the app and nothing to install to use it.

## Use it

- **From a folder:** open `index.html` in a browser.
- **Hosted:** put the repository on any static host as it is. On GitHub, turn on
  Pages for the repository root and it is served from there.

Rosters and the turn tracker are kept in the browser's local storage. The only
thing fetched from the network is the web fonts; offline the page falls back to
system fonts.

## What is in the app

| Tab | What it does |
|---|---|
| Builder | Pick one of 68 army lists and build a roster model by model, with per-model equipment, platoons, dedicated transports, army-wide choices, points, the Force Organisation chart and Combat Patrol limits |
| Learn | The game in the order it is played, a turn tracker to follow at the table, and a worked exchange with dice |
| Datasheets | Every unit of the chosen list |
| Rules | 280 summarised rules, searchable, by chapter |
| Library | What has been extracted and what the app does not do yet |

## Layout

```
index.html, app.js   the app
data/                generated from bok/ - do not edit by hand
bok/                 the body of knowledge: YAML is the source, the .md pages are generated
  rules/             core rules, Combat Patrol, Kill-team, missions, campaigns
  factions/<list>/   one folder per army list (68)
  guide/             the learn-to-play guide
  conversion/        skeleton for adapting units from newer editions
  plan.yaml          the work plan (PLAN.md is the readable copy)
  missing.yaml       what is missing or provisional (MISSING.md is the readable copy)
tools/               validators and generators
AGENTS.md            decisions and conventions for coding agents (CLAUDE.md points to it)
SESSION-LOG.md       history of the chat that built the project, behind the decisions in AGENTS.md
```

`bok/README.md` describes the data model.

## Change the data

Edit the YAML under `bok/`, then rebuild:

```
pip install pyyaml
sh tools/build.sh
```

That checks the rules and army lists, rewrites `data/`, and regenerates the guide.
The data files are small scripts and not `.json`, so that the page also works
when opened from a folder, where browsers refuse to fetch local files.

Other tools: `render_faction.py` (readable page per army list), `render_md.py`
and `render_variants.py` (rules pages), `versions.py` (source-labelled unit
titles), `missing_report.py`, `plan_status.py` and `plan_set.py`.

## Status

Work in progress: 43 of 93 plan steps. See `bok/PLAN.md` for the plan and
`bok/MISSING.md` for gaps and judgement calls. Known limits of the builder:

- Codex Space Marines (4th edition) is the list checked most closely; the others
  are a first pass.
- Lists picked from another codex (Steel Legion, Ulthwe, the Chapter Approved
  lists) are laid over that codex by `tools/build_data.py`. Changes a book gives
  only in words are shown as notes and not enforced.
- Army-wide choices (traits, doctrines, vows) are recorded but mostly not applied.
- Converting armies from newer editions has not started.

## About the source material

This is an unofficial fan project, not affiliated with or endorsed by Games
Workshop. Warhammer 40,000 and its armies are trademarks of Games Workshop
Limited. The BOK holds profiles, points values and rule summaries written from
the printed books; the books themselves, their scans and their text are not in
the repository. Decide for yourself whether a public repository is appropriate
before making it one.
