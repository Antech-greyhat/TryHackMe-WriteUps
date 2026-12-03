# Crack the Hash Level 2 validation

## Repository inspection

The source checkout was clean on `main` at `7a17611`, tracking the local `origin/main` ref for `Antech-greyhat/TryHackMe-WriteUps`. Its tracked tree contains the [Brute It write-up](../bruteit/README.md), 11 images under `bruteit/images/`, and a room-specific `.gitignore`. The root README was absent from the checkout and its available Git history.

I used Brute It as the formatting reference for command explanations, relative image links, and descriptions of terminal evidence. The Crack the Hash Level 2 evidence came from the nine local digest files, the Password Advisor and terminal screenshots, the two Python sources, candidate files, John configuration, and task-specific entries in shell history, John’s session log, and John’s saved results.

## Validation results

| Check | Result |
| --- | --- |
| Markdown and navigation | Parsed all 16 Markdown files with table support. Checked heading order, code fences, relative destinations and anchors, alt text, and the root links to both rooms. All 25 Bash fences passed `bash -n`. |
| Visual evidence | Compared all 19 room PNGs byte for byte with their originals. Each image is unique and linked from its task page. |
| Digests | Reproduced all nine challenge digests from their published candidates with Python or OpenSSL. Confirmed that removing the leading `+` in Task 06 changes the digest. |
| John formats and rules | Confirmed all five format names in John Jumbo and used `--stdout` to check that both `THM01` files, `l33t`, and `NT` produce the expected candidates. The two custom configurations emitted 5,153,632 and 21,296 variants for their respective test seeds. |
| Hashcat | Confirmed raw MD5 in the installed Hashcat mode `0` module. Verified the original `r` rule and the reversed lyric against the captured result and MD5 digest. [Hashcat mode reference](https://hashcat.net/wiki/doku.php?id=example_hashes) |
| Python scripts | Checked syntax and argument help, and compared both scripts byte for byte with the originals. Generated lists matched the saved 8,000,000-line phone lists with and without `+` and the 2,332-line sponsor list. |
| Git scope | `git diff --check` passed. The comparison against `main` shows additions confined to the root README and room directory. The Brute It tree matches the source checkout. |

## Evidence limits

- The original Task 01 rule source is unavailable. The provided reconstruction follows the logged alphabet, suffix length, order, and expansion count, and it generates the matching candidate.
- The nine Password Advisor captures contain the relevant clues. Standalone hint images and screenshots of the failed runs were unavailable. The write-up cites the task-specific session log or shell history for those attempts.
- The Task 06 record confirms success with a regenerated `numbers.txt`. The written `sed` alternative reproduces the same prefix using the saved digits-only list.
- The earlier malformed Task 09 command appears in shell history. Its terminal output was unavailable.
- Verification used the original files and local tools. The assigned CeWL endpoint and rendering on GitHub were unavailable during the audit.

## Review order

The phase branches use the prefix `docs/crack-hash2-`. Review the inspection branch against `main`, then each successive branch against its predecessor. The final branch contains the cumulative changes.

| Branch suffix | Commit subject |
| --- | --- |
| `01-inspection` | docs: record Crack the Hash Level 2 source inspection |
| `02-room` | docs: establish the Crack the Hash Level 2 room layout |
| `03-documentation-style` | docs: define reproduction and evidence conventions |
| `04-tasks` | docs: add all nine Crack the Hash Level 2 investigations |
| `05-evidence` | docs: embed the original Password Advisor and terminal captures |
| `06-resources` | docs: add original generators, rule files, and wordlist sources |
| `07-troubleshooting` | docs: explain failed runs and evidence-backed corrections |
| `08-root-index` | docs: index Brute It and Crack the Hash Level 2 |
| `09-validation` | docs: record validation results and evidence limits |
| `10-change-management` | docs: document the phase-by-phase review order |
| `11-website-metadata` | docs: add room metadata for website integration |
