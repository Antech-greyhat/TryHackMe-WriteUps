# TryHackMe Crack the Hash Level 2

I worked through nine offline password-recovery exercises in the TryHackMe room. The Password Advisor posts gave me clues about names, a town, song lyrics, phone-number formatting, and how a candidate was transformed. Later exercises used raw SHA3-512, BLAKE2b-512, and salted SHA-512 crypt. [TryHackMe room](https://tryhackme.com/room/crackthehashlevel2)

| Platform | Category | Status | Author |
| --- | --- | --- | --- |
| TryHackMe | Cryptography / Password Cracking | Completed | [Antech-greyhat](https://github.com/Antech-greyhat) |

## Task index

| Task | Hash format | Candidate strategy |
| --- | --- | --- |
| [01 · First-name border mutation](tasks/task-01.md) | Raw MD5 | Mentalist names and five-character suffixes |
| [02 · Shorter border mutation](tasks/task-02.md) | Raw MD5 | Women's names and three-character borders |
| [03 · Mexican town](tasks/task-03.md) | Raw MD5 | SecLists cities and leetspeak |
| [04 · Mixed-case name](tasks/task-04.md) | Raw SHA-1 | Six name variants and case toggling |
| [05 · Reversed lyric](tasks/task-05.md) | Raw MD5 | A single lyric and Hashcat reversal |
| [06 · Phone number](tasks/task-06.md) | Raw MD5 | Eight million formatted subscriber numbers |
| [07 · Common password](tasks/task-07.md) | SHA3-512 | RockYou with no mutations |
| [08 · Sponsor-page word](tasks/task-08.md) | BLAKE2b-512 | CeWL and word repetition |
| [09 · Salted password hash](tasks/task-09.md) | SHA-512 crypt | RockYou with no mutations |

## Room layout

| Path | Purpose |
| --- | --- |
| `tasks/` | Individual investigations and command transcripts |
| `screenshots/` | Original advice and terminal captures grouped by task |
| [scripts/](scripts/README.md) | Original Python candidate generators |
| [rules/](rules/README.md) | John the Ripper and Hashcat rule files |
| [wordlists/](wordlists/README.md) | Candidate sources and regeneration instructions |
| [VALIDATION.md](VALIDATION.md) | Evidence inventory and validation results |

## Reproduce the lab runs

> The task pages contain challenge answers and original terminal captures.

1. From this room directory run `ROOM_DIR=$PWD`, then create or enter a separate working directory. Save each task’s digest on one line under the input filename shown on its page. Preserve the whole value, including any dollar signs or other separators.
2. Use John the Ripper Jumbo for the named formats and rules. Get the candidate file from the source listed in the wordlist guide. Place it in the working directory or substitute its installed path. For Task 5, use Hashcat with a working compute backend. Tasks 6 and 8 use Python 3. [Wordlist guide](wordlists/README.md)
3. Compare the recovered candidate to the digest. John’s `--show` reads a prior result from its pot file. A matching digest can also be checked by hashing or encoding the exact candidate bytes, excluding the line terminator.

Command examples use paths relative to this setup. Original screenshots retain the local paths from the lab session. Each page distinguishes observed output from commands supplied for reproduction.

## Website metadata

[metadata.json](metadata.json) records the room title, author, status, and task paths in reading order. Resolve the paths relative to this directory. Resolve each image relative to the Markdown page that links to it.
