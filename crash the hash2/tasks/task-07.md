# Task 07 — A common password under SHA3-512

[Room index](../README.md)

## Challenge Context and Advice

Justin Thyme wanted to keep a common password while switching away from MD5. The Password Advisor mentioned the NIST competition and used the word “keccak” in its reply. That clue made the SHA-3 family a stronger candidate than the digest length alone.

![Password Advisor clue pointing to the NIST SHA-3 competition and Keccak](../screenshots/task-07/advice.png)

## Hash Identification

| Input | Digest size | Format |
| --- | --- | --- |
| `task7.txt` | 128 hex characters, 512 bits | John `Raw-sha3` (SHA3-512) |

```text
ba6e8f9cd4140ac8b8d2bf96c9acd2fb58c0827d556b78e331d1113fcbfe425ca9299fe917f6015978f7e1644382d1ea45fd581aed6298acde2fa01e7d83cdbd
```

SHA3-512 is the NIST-standardized 512-bit hash based on Keccak's sponge construction. SHA-1 returns 160 bits, while SHA-512 is a 512-bit member of SHA-2. The original Keccak-512 and standardized SHA3-512 use different domain separation, so a compatible length can still represent a different calculation. Python's standard SHA3-512 reproduced this digest.

## Methodology and Execution

I chose RockYou because Justin described the password as common. The matching string, including its leading and trailing punctuation, was already in RockYou as an entire line. This is why `--rules=none` was sufficient.

```bash
john --format=Raw-sha3 --wordlist=rockyou.txt --rules=none task7.txt
```

`hashid -m task7.txt` is an optional format check that displays possible matches and associated Hashcat modes where available. The saved run evidence records the John command. A repeat check against John's saved result can use `john --show --format=Raw-sha3 task7.txt`.

## Results and Verification

John's terminal displayed `Raw-SHA3 [SHA3 512 32/64]`, `!@#redrose!@#`, and `1g`. I checked the exact punctuation against the saved match and recomputed the digest.

```bash
printf '%s' '!@#redrose!@#' | openssl dgst -sha3-512
```

![John loads the SHA3-512 digest and recovers one unmodified RockYou entry](../screenshots/task-07/solution.png)

## Lessons Learned

A digest length narrows a search. The challenge clue, tool format, and matching recomputation established the algorithm in this case. A fast cryptographic hash can still be used to check a common password offline.

## References

- [NIST FIPS 202, SHA-3 standard](https://csrc.nist.gov/pubs/fips/202/final)
- [hashID usage](https://github.com/psypanda/hashID)
