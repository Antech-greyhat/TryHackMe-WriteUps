# Task 08 — Repeat a sponsor-page word

[Room index](../README.md)

## Clue

Robyn Banks was advised to pick a word from the linked sponsor page and repeat it two, three, four, or five times. The thread also mentioned a SHA-3 finalist, a password KDF, and WireGuard.

![Password Advisor thread linking to the sponsor page and specifying two to five repetitions](../screenshots/task-08/advice.png)

## Hash

| Input | Digest size | Format |
| --- | --- | --- |
| `task8.txt` | 128 hex characters, 512 bits | John `Raw-Blake2` (BLAKE2b-512) |

```text
9f7376709d3fe09b389a27876834a13c6f275ed9a806d4c8df78f0ce1aad8fb343316133e810096e0999eaf1d2bca37c336e1b7726b213e001333d636e896617
```

BLAKE2 descends from the SHA-3 finalist BLAKE. BLAKE2b supports up to 64 bytes and BLAKE2s up to 32 bytes. The 64-byte digest and Argon2 clue pointed to BLAKE2b-512. WireGuard uses the BLAKE2s variant.

## Generate candidates from the sponsor page

1. I used CeWL with `-d 0` to collect 583 lines from the sponsor page. Set `LAB_HOST` to your assigned lab host.
2. The [Python generator](../scripts/generate_repeated_candidates.py) repeated each word two to five times and wrote 2,332 unique candidates.
3. I passed the generated file directly to John with `--rules=none`.

```bash
cewl -d 0 -w sponsors.txt "http://${LAB_HOST}/rtfm.re/en/sponsors/index.html"
python3 "$ROOM_DIR/scripts/generate_repeated_candidates.py" -i sponsors.txt -o task8_wordlist.txt
john --format=Raw-Blake2 --wordlist=task8_wordlist.txt --rules=none task8.txt
```

## Verify the match

John found `hackinghackinghackinghacking`. Lowercase `hacking` appeared in the scrape, and the fourfold repetition matched the BLAKE2b-512 digest.

```bash
printf '%s' 'hackinghackinghackinghacking' | b2sum -l 512
```

To display the recorded result from John's pot file, run `john --show --format=Raw-Blake2 task8.txt`.

![John identifies BLAKE2b-512 and matches a sponsor word repeated four times](../screenshots/task-08/solution.png)

## References

- [RFC 7693 on BLAKE2](https://www.rfc-editor.org/rfc/rfc7693)
- [RFC 9106 on Argon2](https://www.rfc-editor.org/rfc/rfc9106)
- [WireGuard protocol and primitives](https://www.wireguard.com/protocol/)
- [CeWL](https://github.com/digininja/CeWL)
