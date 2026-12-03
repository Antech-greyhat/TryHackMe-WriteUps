# Task 09 — A RockYou match under SHA-512 crypt

[Room index](../README.md)

## Clue

Warren Peace argued that a strong hash and a salt were enough.

![Password Advisor exchange about a salted password hash](../screenshots/task-09/advice.png)

## Hash

| Input | Record layout | Format |
| --- | --- | --- |
| `task9.txt` | `$6$salt$hash` | John `sha512crypt` |

```text
$6$kI6VJ0a31.SNRsLR$Wk30X8w8iEC2FpasTo0Z5U7wke0TpfbDtSwayrNebqKjYWC4gjKoNEJxO/DkP.YFTLVFirQ5PEh4glQIHuKfA/
```

The `$6$` prefix identifies SHA-512 crypt. John reads the salt from the record and applies the default 5,000 rounds because there is no `rounds=` field. Raw SHA-512 takes an input and returns a 512-bit digest. SHA-512 crypt also uses a salt and a configured number of rounds.

## Run John with the full record

I used the full record with RockYou. The list already contained the candidate as written.

```bash
john --format=sha512crypt --wordlist=rockyou.txt --rules=none task9.txt
```

## Verify the match

John recovered `kakashi1`. OpenSSL reproduces the full record using the embedded salt.

```bash
printf '%s\n' 'kakashi1' | openssl passwd -6 -salt 'kI6VJ0a31.SNRsLR' -stdin
```

To display the recorded result from John's pot file, run `john --show --format=sha512crypt task9.txt`.

![John identifies a SHA-512 crypt record with 5,000 iterations and records one match](../screenshots/task-09/solution.png)

## What failed

Shell history shows `sha512crypt--wordlist` as a single argument. I separated the flags for the captured run. The earlier command's output is unavailable.

## References

- [crypt(5) password hashing formats](https://manpages.debian.org/unstable/libcrypt-dev/crypt.5.en.html)
- [OpenSSL passwd manual](https://docs.openssl.org/3.0/man1/openssl-passwd/)
