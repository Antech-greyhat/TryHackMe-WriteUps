# Task 03 — A Mexican town with leetspeak substitutions

[Room index](../README.md)

## Challenge Context and Advice

Charlotte Ofreize mentioned a holiday in Mexico and a company password policy. The first reply suggested a town from the trip. The follow-up suggested freak or 1337 mutation, replacing letters with visually similar characters.

![Password Advisor thread linking a Mexican town to leetspeak substitutions](../screenshots/task-03/advice.png)

## Hash Identification

| Input | Digest | Format |
| --- | --- | --- |
| `task3.txt` | `f4476669333651be5b37ec6d81ef526f` | John `Raw-MD5` |

The input is 32 hexadecimal characters. John loaded one raw MD5 digest, and the verified candidate produced the same value.

## Methodology and Execution

I used the SecLists security-question list `cities.txt` because a location was the likely base. It contains `Tlaxcalancingo` with an uppercase `T`. John's `l33t` rule generates variants with common letter substitutions, including `a` to `@` and `o` to `0`. Those substitutions generate the matching text from this city name.

```bash
john task3.txt --format=Raw-MD5 --wordlist=cities.txt --rules=l33t
```

## Results and Verification

John reported `Tl@xc@l@ncing0` and `1g`. The two characters resembling `1` in the screenshot are lowercase `l`. The string contains three `@` characters, keeps the lowercase `i`, and ends with the digit `0`. I checked the transcription against John's saved result and the digest.

```bash
printf '%s' 'Tl@xc@l@ncing0' | md5sum
```

![John applies the l33t rule to SecLists cities.txt and records one raw MD5 match](../screenshots/task-03/solution.png)

## Failed Attempts and Troubleshooting

I built Mexico-specific town lists and tried `mexicotowns.txt` both with the Task 02 border rule and with John’s default wordlist behavior.

```bash
john task3.txt --format=Raw-MD5 --wordlist=mexicotowns.txt --rules=THM01
john task3.txt --format=Raw-MD5 --wordlist=mexicotowns.txt
```

The log shows that both sessions finished without a recovery. I then changed both the source and mutation. The successful city-list entry and plaintext show that the match required substitutions within the name. The retained `mexico.txt` contains `Tlaxcalancingo`, and the attempted `mexicotowns.txt` lacks that exact entry.

## Lessons Learned

The place-name clue gave me the candidate source. The policy clue gave me the transformation. Separating those decisions made it easier to revise my approach after the first runs.

## References

- [SecLists cities.txt](https://github.com/danielmiessler/SecLists/blob/master/Miscellaneous/Security-Question-Answers/cities.txt)
- [John the Ripper Jumbo rules configuration](https://github.com/openwall/john/blob/bleeding-jumbo/run/korelogic.conf)
