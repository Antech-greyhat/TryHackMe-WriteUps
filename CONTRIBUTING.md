# Contributing to TryHackMe Write-Ups

You can contribute a room you worked through, correct a step you verified, or fix a broken reference. For an existing room, open its write-up from the directory and make the change in that folder. [Room directory](./README.md#room-directory)

## Organize a new room

Create a top-level folder for the room, using its TryHackMe URL slug when practical. Put `README.md` and `metadata.json` together at the top of that folder. Add supporting directories as the walkthrough needs them.

| Path inside the room | What belongs there |
| --- | --- |
| `README.md` | The walkthrough, or an introduction and task index for a longer room. |
| `metadata.json` | The room details used in the repository directory. |
| `images/` or `screenshots/` | Screenshots referenced from the text. |
| `tasks/` | Individual task pages linked in order from the room README. |
| `scripts/`, `rules/`, `wordlists/` | Resources used in the walkthrough. For large wordlists, document the source or how to generate them. |

Letter keeps its investigation on one page. Crack the Hash Level 2 uses a task index so readers can go straight to an exercise. [Letter walkthrough](./letter/README.md) · [Crack the Hash Level 2 task index](./crash%20the%20hash2/README.md#task-index)

## Write the walkthrough

1. **Introduce the room.** Give its official title, link directly to `https://tryhackme.com/room/<slug>`, and describe the objective and starting clues. Mention any setup that affects the result.
2. **Follow the room’s task order.** Explain what prompted each step, which tool or command you used, and what the output showed. Put commands in fenced code blocks and explain the arguments that matter. Include a failed attempt when it explains why you changed approach.
3. **Show how you verified each finding.** Quote the relevant output or place a screenshot beside the step it supports. Give images descriptive alt text and link them relative to the Markdown file that displays them.
4. **Close with what you learned.** Credit the sources you used and link to the tool documentation or original material that supports your explanation.

Redact room flags, protected answers, credentials, and tokens from text, filenames, code, and screenshots. Make a redacted copy of each image that shows sensitive details. Cover exposed IP addresses, terminal usernames, and hostnames while keeping the surrounding evidence readable.

## Describe the room in metadata.json

Use the official title and URL, choose a category that reflects the work, and set `status` to `Documented` for a new write-up. Letter provides a complete example. [Letter metadata](./letter/metadata.json)

```json
{
  "title": "Letter",
  "platform": "TryHackMe",
  "roomUrl": "https://tryhackme.com/room/letter",
  "category": "Open-source intelligence (OSINT)",
  "status": "Documented",
  "readme": "README.md"
}
```

After a push to `main`, the directory workflow looks for a TryHackMe room URL in each top-level room’s `README.md`. It uses the `title`, `category`, and `status` strings from the metadata to update the root README table automatically. [Room directory workflow](./.github/workflows/update-room-directory.yml)

## Submit a pull request

1. Create a branch from the repository’s current `main`. If you work from a fork, sync it first.
2. For a room change, preview the Markdown and follow its image, task, and resource links. From the room folder, run `python3 -m json.tool metadata.json` to check the JSON syntax.
3. Stage the files for your change. Review `git diff --cached` for unintended edits, deletions, or exposed answers, then run `git diff --cached --check` before committing.
4. Push your branch and open a pull request against `main`. Name the room, summarize what you added or corrected, and tell reviewers how you verified it.
