# Task 08 — Repeat a sponsor-page word

[Room index](../README.md)

## Challenge Context and Advice

Robyn Banks was advised to pick a word from the linked sponsor page and repeat it two, three, four, or five times. The discussion also mentioned a SHA-3 finalist, the Password Hashing Competition winner's KDF, GNU core utilities, and WireGuard.

![Password Advisor thread linking to the sponsor page and specifying two to five repetitions](../screenshots/task-08/advice.png)

## Hash Identification

| Input | Digest size | Format |
| --- | --- | --- |
| `task8.txt` | 128 hex characters, 512 bits | John `Raw-Blake2` (BLAKE2b-512) |

```text
9f7376709d3fe09b389a27876834a13c6f275ed9a806d4c8df78f0ce1aad8fb343316133e810096e0999eaf1d2bca37c336e1b7726b213e001333d636e896617
```

BLAKE2 descends from the BLAKE finalist. BLAKE2b is designed around 64-bit words and supports digests up to 64 bytes. BLAKE2s uses 32-bit words and supports up to 32 bytes. The size made BLAKE2b-512 plausible, and its use in Argon2 fit the KDF clue. GNU's `b2sum` also uses BLAKE2b. WireGuard uses BLAKE2s. John reported BLAKE2b-512 for the successful candidate.

## Methodology and Execution

1. I ran CeWL with `-d 0` to collect candidate words from the supplied sponsor page without following its links. Substitute the lab instance host for `LAB_HOST`. The captured candidate source had 583 lines.
2. I fed `sponsors.txt` into the [original Python generator](../scripts/generate_repeated_candidates.py). It trims whitespace, skips blank lines, repeats each word two through five times without separators, and writes the first occurrence of each unique candidate. The generated list had 2,332 lines.
3. I passed `task8_wordlist.txt` to John. The terminal shows that filename. The list already contained the completed forms.

```bash
cewl -d 0 -w sponsors.txt "http://${LAB_HOST}/rtfm.re/en/sponsors/index.html"
python3 "$ROOM_DIR/scripts/generate_repeated_candidates.py" -i sponsors.txt -o task8_wordlist.txt
john --format=Raw-Blake2 --wordlist=task8_wordlist.txt --rules=none task8.txt
```

## Results and Verification

John reported `hackinghackinghackinghacking` and `1g`. The scrape contained lowercase `hacking`, and the repeat generator produced the recovered fourfold variant. Recomputing BLAKE2b-512 matched the digest.

```bash
printf '%s' 'hackinghackinghackinghacking' | b2sum -l 512
```

To display the recorded result from John's pot file, run `john --show --format=Raw-Blake2 task8.txt`.

![John identifies BLAKE2b-512 and matches a sponsor word repeated four times](../screenshots/task-08/solution.png)

## Lessons Learned

Repeating one word increases string length without increasing the number of independent word choices. This challenge narrowed the search to a page and four repetition counts per word.

## References

- [RFC 7693 on BLAKE2](https://www.rfc-editor.org/rfc/rfc7693)
- [RFC 9106 on Argon2](https://www.rfc-editor.org/rfc/rfc9106)
- [WireGuard protocol and primitives](https://www.wireguard.com/protocol/)
- [CeWL](https://github.com/digininja/CeWL)
