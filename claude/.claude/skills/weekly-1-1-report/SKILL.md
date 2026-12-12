---
name: weekly-1-1-report
description: Generate Eric's weekly 1-1 status report (git commits + GitHub PRs + Jira refs + peer-agent context) covering the past 7 days, and publish it as a private Google Doc.
disable-model-invocation: true
---

Read-only reporting skill. Never open/edit/comment on GitHub or Jira — gather and summarize only.

## 1. Window and repo

- Window: past 7 days from today.
- Repo: `~/dev/hmnd/hmnd_robot`. Run all git/gh commands from there.
- Author email: `eric.kapilik@thehumanoid.ai`.

## 2. Gather

- `git log --all --author="eric.kapilik@thehumanoid.ai" --since="7 days ago" --pretty=format:"%h|%ad|%s" --date=short`
- `gh pr list --author "@me" --state all --search "updated:>=<7-days-ago-date>" --json number,title,url,state,mergedAt,createdAt,updatedAt,headRefName --limit 100`
- For any commit on a branch with no matching PR (`gh pr list --head <branch>` empty), note it as in-progress/no-PR-yet rather than dropping it.
- Extract Jira ticket refs (`HECO-\d+`, `HECP-\d+`) from commit subjects and PR titles; attach next to the relevant item.

## 3. Ask every peer agent session (best-effort, non-blocking)

- Call `ListAgents`. Send one `SendMessage` to EVERY peer session listed (don't try to guess relevance from the name/topic first — that guessing has been wrong before; let each agent self-select). Generic ask: "Generating this week's 1-1 report — if you've been doing sustained work worth reporting on, send a tight bullet summary (progress, key findings, blockers, PR/ticket refs). Skip if not applicable, don't block on this."
- Do not wait for replies before proceeding to gather + draft. Whatever replies land before you finalize the doc get folded in, each as its own "top priority" section (most substantive/highest-signal one first if there are several). If nothing lands in time, proceed without a top-priority section — don't pad the report with a placeholder.

## 4. Structure

Group bullets by workstream/topic — not by PR/git lifecycle state (merged/in-review/blocked is how Claude tracks state, not how the reader consumes it). Order topics by priority to the reader, highest first; a compressed, low-key bucket for secondary/support work goes last. Do not use a literal "top priority" or "high priority" header — ordering and space communicate priority on their own. Read `~/.hmnd-eric/reports/weekly-report-template.md` fresh each run for the current topic names/grouping (Eric revises it as workstreams shift), but the grouping principle above is the constant.

Example shape (topics vary week to week as workstreams shift):

```
<date range>

<workstream A>:
- outcome / finding, ticket ref, PR link if applicable

<workstream B>:
- ...

<low-key/secondary bucket, e.g. "vancouver support">:
- brief, easy, no blockers/friction language unless asked
```

Every bullet is 1-2 lines max. If nothing belongs in a section, omit it rather than writing "none."

## 5. Style

Audience: manager, London HQ. Cares primarily whether high-priority beta
workstreams are moving — currently Synapse, CSV, impedance-control
unification. Everything else is secondary.

- Group bullets by workstream/topic, ordered by what he cares about most.
  Do not use a literal "high priority" header — ordering + brevity carries
  the priority signal.
- State results and facts, not process. Never explain why something matters
  ("prevents a prod issue") or narrate engineering mechanics (branch
  splits, rebase hygiene) — say what was found/fixed and cite the ticket.
- Match tense/status exactly to reality: don't say "merged" for something
  pending, "fix pending" for something only understood, or "started" for
  something further along. When unsure, ask rather than round up.
- Verify every ticket cited is still live/correct status before including
  it (a live Jira lookup, not memory) — a cancelled or stale ticket is
  worse than none.
- Low-priority/support work (office bring-up, admin/maintainer chores,
  one-off tool support) gets a short, easy, low-friction bucket at the
  end — skip blockers/struggle details there entirely unless asked.
- Write plain, terse, "lazy engineer" style throughout — no adjectives
  selling the work, no justification clauses.

## 6. Publish and notify

- Build the report as HTML (`<b>` for section labels, `<ul><li>` for bullets, `<a href="...">` for PR links) — this converts cleanly to native Google Docs formatting.
- Create a NEW Google Doc each run via `mcp__claude_ai_Google_Drive__create_file` (`contentMimeType: "text/html"`, no `disableConversionToGoogleType`) — there is no way to overwrite an existing Doc's body through this connector's `update_file` (title/parent only), so don't try to find-and-update a prior week's doc.
- Title: `Claude weekly report - <today's date, YYYY-MM-DD>` (e.g. `Claude weekly report - 2026-08-18`).
- Put it in the "Weekly Reports" Drive folder (id `1qGlw-yfMR0BEoT54BWKOTCBm7CH8hhlQ`, at Drive root) — pass that as `parentId` on `create_file`. If that folder is ever missing/deleted, `search_files` for `title = 'Weekly Reports' and mimeType = 'application/vnd.google-apps.folder'` before falling back to creating it fresh.
- Default privacy (owned solely by the connected account, not shared) is correct — do not call `share_file`.
- Also save the same content as plain markdown to `~/.hmnd-eric/reports/weekly-report-<today's-date>.md` as a local archive (the Doc history isn't otherwise browsable week-to-week).
- Send a `PushNotification` with a one-line summary of the top-priority item (or the most notable merged/in-review item if no peer-agent reply landed) AND the new Doc's `viewUrl`.
