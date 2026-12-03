# Task 07 — A common password under SHA3-512

[Room index](../README.md)

## Clue

Justin Thyme wanted to keep a common password while switching away from MD5. The Password Advisor mentioned the NIST competition and used the word “keccak” in its reply. That pointed to SHA-3.

![Password Advisor clue pointing to the NIST SHA-3 competition and Keccak](../screenshots/task-07/advice.png)

## Hash

| Input | Digest size | Format |
| --- | --- | --- |
| `task7.txt` | 128 hex characters, 512 bits | John `Raw-sha3` (SHA3-512) |

```text
ba6e8f9cd4140ac8b8d2bf96c9acd2fb58c0827d556b78e331d1113fcbfe425ca9299fe917f6015978f7e1644382d1ea45fd581aed6298acde2fa01e7d83cdbd
```

SHA3-512 uses the Keccak sponge standardized in FIPS 202. SHA-1 returns 160 bits. SHA-512 also returns 512 bits, and it belongs to SHA-2. Keccak-512 and SHA3-512 use different domain-separation values, so a 128-character hexadecimal digest alone leaves several possibilities.

## Test RockYou as written

I started with RockYou because the clue described a common password. The list already contained the entire string, including the punctuation.

```bash
john --format=Raw-sha3 --wordlist=rockyou.txt --rules=none task7.txt
```

`hashid -m task7.txt` is an optional format check that displays possible matches and associated Hashcat modes where available. The saved run evidence records the John command. A repeat check against John's saved result can use `john --show --format=Raw-sha3 task7.txt`.

## Verify the match

John reported one match under `Raw-SHA3`, and OpenSSL reproduced the digest.

```bash
printf '%s' '!@#redrose!@#' | openssl dgst -sha3-512
```

![John loads the SHA3-512 digest and recovers one unmodified RockYou entry](../screenshots/task-07/solution.png)

## References

- [NIST FIPS 202, SHA-3 standard](https://csrc.nist.gov/pubs/fips/202/final)
- [hashID usage](https://github.com/psypanda/hashID)
