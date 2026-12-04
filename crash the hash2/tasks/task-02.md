# Task 02 — Three-character border mutation

[Room index](../README.md)

## Challenge Context and Advice

Levy Tate said he used his daughter's name. The Password Advisor pointed him to the same border mutation as in Task 01. I switched to a women's first-name list and ultimately narrowed the mutation to three characters.

![Levy's Password Advisor post suggesting border mutation on a daughter's name](../screenshots/task-02/advice.png)

## Hash Identification

| Input | Digest | Format |
| --- | --- | --- |
| `task2.txt` | `7463fcb720de92803d179e7f83070f97` | John `Raw-MD5` |

John loaded one raw MD5 digest. Its 32-character hexadecimal encoding is compatible with a 128-bit result, and rehashing the exact plaintext confirmed the format.

## Methodology and Execution

I used `women.txt`, a 1,000-line list containing `angelita`. The [original Task 02 rule](../rules/task-02-thm01.conf) capitalizes each name with `c` and adds three characters from the digits and symbols declared in each bracket set. Its append line uses `$` and its prepend line uses `^`. The successful append expansion was `c$3$5$!`.

```bash
john --config="$ROOM_DIR/rules/task-02-thm01.conf" task2.txt \
  --format=Raw-MD5 --wordlist=women.txt --rules=THM01
```

## Results and Verification

The terminal reported `Angelita35!` and `1g`. That capitalization and suffix also appear in John's saved result. This verification uses the challenge digest directly.

```bash
printf '%s' 'Angelita35!' | md5sum
```

![John records one raw MD5 match with the revised THM01 rule](../screenshots/task-02/solution.png)

## Failed Attempts and Troubleshooting

An earlier run used the same command shape and wordlist while `THM01` still contained Task 01's five-character suffix rule. The log records an exhaustive 5,153,632,000 candidate checks in one run and no recovery. The shorter configuration produced the exact three-character suffix `35!` on `Angelita`. A rule that always adds five characters could never generate that candidate from the original name.

## Lessons Learned

A candidate list can contain the right base word and still miss the password. Here the same rule name referred to configurations with different suffix lengths, so checking the loaded configuration mattered.

## References

- [John the Ripper wordlist rule syntax](https://www.openwall.com/john/doc/RULES.shtml)
