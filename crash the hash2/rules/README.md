# Candidate transformation rules

John the Ripper Jumbo accepts a specific configuration through `--config`. The two John files both define `THM01`. Select the file for the task so the rule name resolves to the correct version.

| Task | File or rule | Behavior and provenance |
| --- | --- | --- |
| 01 | [task-01-thm01.conf](task-01-thm01.conf) | Log-based reconstruction. Capitalizes a name and appends five characters from the logged alphabet. John's original log starts at `cAz"00000"` and records `cAz"1234*"` next to the recovery. An exhaustive run of the old configuration against Task 02 ends at `cAz"+++++"` and records 5,153,632 expansions. |
| 02 | [task-02-thm01.conf](task-02-thm01.conf) | Original local John rule. Capitalizes a name, then appends or prepends three digits or symbols. The successful log records `c$3$5$!`. |
| 03 | `l33t` | John Jumbo's built-in leetspeak rule uses single and combined substitutions. |
| 04 | `NT` | John Jumbo's built-in case-toggling rule. |
| 05 | [reverse.rule](reverse.rule) | Original one-line Hashcat rule. Its `r` reverses all characters in a candidate. |

- [John the Ripper wordlist rule syntax](https://www.openwall.com/john/doc/RULES.shtml)
- [Hashcat rule-based attack](https://hashcat.net/wiki/doku.php?id=rule_based_attack)
