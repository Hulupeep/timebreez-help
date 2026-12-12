# Nightly help update (Hulupeep/timebreez#1175)

Each night the help site is brought in step with what merged to timebreez main.
Since 12 Dec 2026 it also keeps the machine-readable help current, so the app
help service, the MCP `product_help` tool and the Teams bot answer from the same
checked source.

## What is published

| File | For | Source |
|---|---|---|
| `/help-index.json` | Bots and the app: task guides with exact steps, plus every section of every page | `_data/guides.yml` + `docs/app/*.md`, built by Jekyll on every deploy |
| `/llms.txt` | Any AI client that looks for it: a plain list of tasks and pages | Same |

`help-index.json` is `{ version, generatedAt, checkedAgainstSha, checkedOn, appUrl, docsUrl, guides[], sections[] }`.

- A **guide** is one task: `id, title, phrases, roles, access, steps, note?, appPath?, context?, action?, articlePath, articleUrl, updatedAt`.
  - `context` names the facts about the asker's own organisation that improve the answer. The server fills them in. This site is public: no organisation's names, people or settings ever go here.
  - `action` is `{ tool, args }`, set only when that chat tool is merged on timebreez main. It is what lets a bot offer to do the task. The server checks the person's permission when it runs.
- A **section** is one `##` heading of one page: `id, topic, title, heading, url, text`.

Readers drop a guide that breaks the limits in `scripts/check_guides.py`.

## Extra steps for each nightly run

After updating pages and What's new, and before the build:

1. For every user-facing PR, ask: did it add, rename or remove a task a person would ask "how do I…" about? If so, add or fix that guide in `_data/guides.yml`, from the code on main. Set its `updatedAt`.
2. If a PR merged a new chat tool that performs a guide's task, add `action` to that guide. If a tool was removed, remove the `action`.
3. Build the site, then run `python3 scripts/check_guides.py <timebreez checkout>`. It fails when a **bold label** in a guide is no longer in the app, a link points at a heading that is gone, or a guide breaks the readers' limits. Fix the guide from the code. Never loosen the check to pass.
4. In the run summary, list guides added, changed or failing, and tasks people asked for that have no guide (the help tickets table, once it is live).
