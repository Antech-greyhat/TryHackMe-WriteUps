# Task 09 — A RockYou match under SHA-512 crypt

[Room index](../README.md)

## Challenge Context and Advice

Warren Peace argued that a strong hash and a salt were enough. The digest provided a password-hash record with enough structure to select the format before testing candidates.

![Password Advisor exchange about a salted password hash](../screenshots/task-09/advice.png)

## Hash Identification

| Input | Record layout | Format |
| --- | --- | --- |
| `task9.txt` | `$6$salt$hash` | John `sha512crypt` |

```text
$6$kI6VJ0a31.SNRsLR$Wk30X8w8iEC2FpasTo0Z5U7wke0TpfbDtSwayrNebqKjYWC4gjKoNEJxO/DkP.YFTLVFirQ5PEh4glQIHuKfA/
```

The `$6$` prefix identifies SHA-512 crypt. John reads the embedded salt `kI6VJ0a31.SNRsLR` from the input record and uses it for each candidate. The terminal reported 5,000 iterations, the default used when an explicit `rounds=` field is absent. Raw SHA-512 returns a 512-bit digest from one hash operation. SHA-512 crypt combines the password and salt in an iterated construction and encodes its result in the record.

## Methodology and Execution

I tried RockYou directly before testing mutations. The exact candidate already occurs in the list. I supplied the full record so John could parse the algorithm marker, salt, and encoded value.

```bash
john --format=sha512crypt --wordlist=rockyou.txt --rules=none task9.txt
```

## Results and Verification

The capture displayed `kakashi1` and `1g`, and John's saved match agrees. OpenSSL can recompute the entire record using the lab salt.

```bash
printf '%s\n' 'kakashi1' | openssl passwd -6 -salt 'kI6VJ0a31.SNRsLR' -stdin
```

To display the recorded result from John's pot file, run `john --show --format=sha512crypt task9.txt`.

![John identifies a SHA-512 crypt record with 5,000 iterations and records one match](../screenshots/task-09/solution.png)

## Failed Attempts and Troubleshooting

Shell history shows an earlier command with `sha512crypt--wordlist` joined together. That spelling folds the wordlist flag into the format value. The captured run uses a space before `--wordlist` and John loads the expected format. The malformed invocation's output was unavailable.

## Lessons Learned

A salt makes equal passwords produce different records when the salts differ, and the work factor increases the cost of each guess. A candidate wordlist can still contain the matching password.

## References

- [crypt(5) password hashing formats](https://manpages.debian.org/unstable/libcrypt-dev/crypt.5.en.html)
- [OpenSSL passwd manual](https://docs.openssl.org/3.0/man1/openssl-passwd/)
