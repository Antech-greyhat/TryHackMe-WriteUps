# TryHackMe Crack the Hash Level 2

I worked through nine offline password-recovery exercises in the TryHackMe room. The Password Advisor posts gave me clues about names, a town, song lyrics, phone-number formatting, and how a candidate was transformed. Later exercises used raw SHA3-512, BLAKE2b-512, and salted SHA-512 crypt. [TryHackMe room](https://tryhackme.com/room/crackthehashlevel2)

| Platform | Category | Status | Author |
| --- | --- | --- | --- |
| TryHackMe | Cryptography / Password Cracking | Completed | [Antech-greyhat](https://github.com/Antech-greyhat) |

## Room layout

| Path | Purpose |
| --- | --- |
| `tasks/` | Individual investigations and command transcripts |
| `screenshots/` | Original advice and terminal captures grouped by task |
| `scripts/` | Original Python candidate generators |
| `rules/` | John the Ripper and Hashcat rule files |
| `wordlists/` | Candidate sources and regeneration instructions |
| [VALIDATION.md](VALIDATION.md) | Evidence inventory and validation results |

## Reproduce the lab runs

> The task pages contain challenge answers and original terminal captures.

1. Create a working directory and save each task’s digest on one line under the input filename shown on its page. Preserve the whole value, including any dollar signs or other separators.
2. Use John the Ripper Jumbo for the named formats and rules. Put the specified candidate file in the working directory or substitute its installed path. For Task 5, use Hashcat with a working compute backend. Tasks 6 and 8 use Python 3.
3. Compare the recovered candidate to the digest. John’s `--show` reads a prior result from its pot file. A matching digest can also be checked by hashing or encoding the exact candidate bytes, excluding the line terminator.

Command examples use paths relative to this setup. Original screenshots retain the local paths from the lab session. Each page distinguishes observed output from commands supplied for reproduction.
