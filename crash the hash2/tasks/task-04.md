# Task 04 — Mixed case on a name

[Room index](../README.md)

## Clue

David Guettapan said he would use his name. The Password Advisor recommended changing the capitalization.

![David's Password Advisor thread suggesting case mutation on his name](../screenshots/task-04/advice.png)

## Hash

| Input | Digest | Format |
| --- | --- | --- |
| `task4.txt` | `a3a321e1c246c773177363200a6c0466a5030afc` | John `Raw-sha1` |

John loaded the 160-bit digest as raw SHA-1. HMAC-SHA1 uses a secret key as part of the calculation.

## Preview mixed-case variants

I put six forms in [david.txt](../wordlists/david.txt), including both name orders, with and without a space, and each name on its own. I used `--stdout` to preview capitalization changes from John's `NT` rule before testing them with `--format=Raw-sha1`.

```bash
cp "$ROOM_DIR/wordlists/david.txt" .
john --wordlist=david.txt --rules=NT --stdout | head -n 20
john --format=Raw-sha1 --wordlist=david.txt task4.txt --rules=NT
```

![John stdout preview of case variants from the six-line name list](../screenshots/task-04/case-variant-preview.png)

## Verify the match

John recovered `DavIDgUEtTApAn` from `DavidGuettapan` by changing its capitalization.

```bash
printf '%s' 'DavIDgUEtTApAn' | sha1sum
```

![John loads one raw SHA-1 digest and recovers the mixed-case name](../screenshots/task-04/solution.png)

## References

- [John the Ripper Jumbo configuration](https://github.com/openwall/john/blob/bleeding-jumbo/run/john.conf)
- [RFC 2104 on HMAC](https://www.rfc-editor.org/rfc/rfc2104)
