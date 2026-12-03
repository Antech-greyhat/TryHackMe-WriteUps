# Task 03 — A Mexican town with leetspeak substitutions

[Room index](../README.md)

## Clue

Charlotte Ofreize mentioned a holiday in Mexico and a company password policy. The first reply suggested a town from the trip. The follow-up suggested leetspeak substitutions.

![Password Advisor thread linking a Mexican town to leetspeak substitutions](../screenshots/task-03/advice.png)

## Hash

| Input | Digest | Format |
| --- | --- | --- |
| `task3.txt` | `f4476669333651be5b37ec6d81ef526f` | John `Raw-MD5` |

## Try the city list

The SecLists security-question list `cities.txt` contains `Tlaxcalancingo`. John's `l33t` rule produces variants by replacing letters with lookalikes. Here it changed the three `a` characters to `@` and the final `o` to `0`.

```bash
john task3.txt --format=Raw-MD5 --wordlist=cities.txt --rules=l33t
```

## Verify the match

John recovered `Tl@xc@l@ncing0`. The two characters that look like `1` in the screenshot are lowercase `l`.

```bash
printf '%s' 'Tl@xc@l@ncing0' | md5sum
```

![John applies the l33t rule to SecLists cities.txt and records one raw MD5 match](../screenshots/task-03/solution.png)

## What failed

I built Mexico-specific town lists and tried `mexicotowns.txt` both with the Task 02 border rule and with John’s default wordlist behavior.

```bash
john task3.txt --format=Raw-MD5 --wordlist=mexicotowns.txt --rules=THM01
john task3.txt --format=Raw-MD5 --wordlist=mexicotowns.txt
```

Neither run found a match. The attempted `mexicotowns.txt` lacks the spelling `Tlaxcalancingo`. The separate `mexico.txt` contains it.

## References

- [SecLists cities.txt](https://github.com/danielmiessler/SecLists/blob/master/Miscellaneous/Security-Question-Answers/cities.txt)
- [John the Ripper Jumbo rules configuration](https://github.com/openwall/john/blob/bleeding-jumbo/run/korelogic.conf)
