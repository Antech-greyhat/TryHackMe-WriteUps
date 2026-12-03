# Crack the Hash Level 2

Nine offline password-recovery tasks. The Password Advisor threads point to the candidate sources and mutations. The task pages pair those clues with the commands and terminal results. [TryHackMe room](https://tryhackme.com/room/crackthehashlevel2)

## Tasks

| Task | Hash | Candidate source and mutation |
| --- | --- | --- |
| [01 · First name and suffix](tasks/task-01.md) | Raw MD5 | Mentalist names with five-character suffixes |
| [02 · Shorter border mutation](tasks/task-02.md) | Raw MD5 | Mentalist names with three-character prefixes or suffixes |
| [03 · Mexican town](tasks/task-03.md) | Raw MD5 | SecLists cities with leetspeak substitutions |
| [04 · Mixed-case name](tasks/task-04.md) | Raw SHA-1 | Six name variants with case toggling |
| [05 · Reversed lyric](tasks/task-05.md) | Raw MD5 | One lyric reversed by Hashcat |
| [06 · Phone number](tasks/task-06.md) | Raw MD5 | Eight million numbers with the `+1721` prefix |
| [07 · Common password](tasks/task-07.md) | SHA3-512 | RockYou entries as written |
| [08 · Sponsor-page word](tasks/task-08.md) | BLAKE2b-512 | CeWL scrape with each word repeated two to five times |
| [09 · Salted password hash](tasks/task-09.md) | SHA-512 crypt | RockYou entries as written |

## Run the examples

1. From this directory, run `ROOM_DIR=$PWD` before changing into your lab working directory.
2. Save each task's digest on one line in the named input file. Put the candidate list in the same working directory. [Wordlist sources](wordlists/README.md)
3. Use John the Ripper Jumbo for the `john` commands, Hashcat for Task 05, and Python 3 for the generators. The pages include commands to verify the recovered strings.

[Python scripts](scripts/README.md) · [Candidate rules](rules/README.md) · [Room metadata](metadata.json)
