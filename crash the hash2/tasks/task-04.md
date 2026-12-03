# Task 04 — Mixed case on a name

[Room index](../README.md)

## Challenge Context and Advice

David Guettapan said he would use his name. The Password Advisor recommended case mutation, so I built a six-line list from his first name and surname. It included both orders, joined and spaced forms, and the individual names.

![David's Password Advisor thread suggesting case mutation on his name](../screenshots/task-04/advice.png)

## Hash Identification

| Input | Digest | Format |
| --- | --- | --- |
| `task4.txt` | `a3a321e1c246c773177363200a6c0466a5030afc` | John `Raw-sha1` |

The 40 hexadecimal characters encode 160 bits. The capture identifies raw SHA-1, and a plain SHA-1 calculation reproduces the digest without a key. HMAC-SHA1 uses SHA-1 inside a keyed message authentication code.

## Methodology and Execution

I saved the six variants in [david.txt](../wordlists/david.txt).

I used John's `NT` rule as a case toggler. The rule name refers to its original use. The `--format` option determines which algorithm John tests independently of the rule used to generate candidates.

1. I previewed candidates with `--stdout` and checked that the rule produced mixed-case variants.
2. I ran the same rule with the raw SHA-1 input.

```bash
cp "$ROOM_DIR/wordlists/david.txt" .
john --wordlist=david.txt --rules=NT --stdout | head -n 20
john --format=Raw-sha1 --wordlist=david.txt task4.txt --rules=NT
```

![John stdout preview of case variants from the six-line name list](../screenshots/task-04/case-variant-preview.png)

## Results and Verification

John reported `DavIDgUEtTApAn` and `1g`. The characters appear in the same order as `DavidGuettapan` and differ only in case. The terminal capture, John's saved result, and independent SHA-1 calculation agree.

```bash
printf '%s' 'DavIDgUEtTApAn' | sha1sum
```

![John loads one raw SHA-1 digest and recovers the mixed-case name](../screenshots/task-04/solution.png)

## Lessons Learned

A preview made it possible to check the mutation in isolation. A six-word list was enough once the Password Advisor revealed the likely base and the type of variation.

## References

- [John the Ripper Jumbo configuration](https://github.com/openwall/john/blob/bleeding-jumbo/run/john.conf)
- [RFC 2104 on HMAC](https://www.rfc-editor.org/rfc/rfc2104)
