# Task 05 — Reverse a line of lyrics

[Room index](../README.md)

## Challenge Context and Advice

Jack Pott mentioned Adele and said his existing password was already long. The Password Advisor suggested reversing the character order. I treated a full lyric as one candidate so the spaces and each character's position would survive the transformation.

![Password Advisor thread pointing to Adele's lyrics and reversing character order](../screenshots/task-05/advice.png)

## Hash Identification

| Input | Digest | Format |
| --- | --- | --- |
| `task5.txt` | `d5e085772469d544a447bc8250890949` | Hashcat `-m 0` (raw MD5) |

Hashcat loaded one digest and reported its raw-hash and unsalted optimizations. Recomputing MD5 on the reversed lyric confirmed the input format.

## Methodology and Execution

1. I put the phrase `No river is too wide or too deep for me to swim to you` on one line in `test-lyrics.txt`.
2. I used the one-line rule file [reverse.rule](../rules/reverse.rule). Its lowercase `r` reverses each candidate character by character. `--stdout` shows the transformed candidate before any hashing.
3. I ran the straight dictionary attack. `-m 0` selects MD5, and `-r` tells Hashcat to transform each line with the rules in the named file.

```bash
hashcat --stdout test-lyrics.txt -r "$ROOM_DIR/rules/reverse.rule"
hashcat -m 0 task5.txt test-lyrics.txt -r "$ROOM_DIR/rules/reverse.rule"
```

## Results and Verification

The terminal summary recorded one dictionary entry and one rule. The final line paired the digest with the plaintext below.

```text
uoy ot miws ot em rof peed oot ro ediw oot si revir oN
```

I reproduced the digest by passing the exact recovered text to MD5. The leading lowercase `u`, spaces, and final uppercase `N` are part of the input.

```bash
printf '%s' 'uoy ot miws ot em rof peed oot ro ediw oot si revir oN' | md5sum
```

![Hashcat reports one lyric and one reversal rule, then prints the digest and recovered line](../screenshots/task-05/solution.png)

## Lessons Learned

The challenge disclosed both the source and a reversible transformation. That reduced the successful run to one candidate despite its length.

## References

- [Hashcat rule-based attack](https://hashcat.net/wiki/doku.php?id=rule_based_attack)
- [Hashcat example hashes and mode numbers](https://hashcat.net/wiki/doku.php?id=example_hashes)
