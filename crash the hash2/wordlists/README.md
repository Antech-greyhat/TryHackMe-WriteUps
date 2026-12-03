# Wordlist sources and generation

Use one candidate per line. Keep the case, spaces, and punctuation shown in each task. The commands on the task pages assume the working directory contains the hash files and candidate lists.

| Task | Filename | Source or regeneration method |
| --- | --- | --- |
| 01 | `wordlist.txt` | Export Mentalist's 1,000 common men's names or convert the upstream `Common_Names_Men.txt` to LF. |
| 02 | `women.txt` | Export Mentalist's 1,000 common women's names or convert the upstream `Common_Names_Women.txt` to LF. |
| 03 | `cities.txt` | Use SecLists' `Miscellaneous/Security-Question-Answers/cities.txt`. |
| 04 | `david.txt` | Use the [original six-line name list](david.txt). |
| 05 | `test-lyrics.txt` | Save the forward-order line shown in [Task 05](../tasks/task-05.md) as one candidate. Hashcat applies the reversal rule. |
| 06 | `numbers.txt` | Run the [phone-number generator](../scripts/README.md#task-06--phone-number-candidates) with its default `+1721` prefix and set the output filename. |
| 07, 09 | `rockyou.txt` | Obtain the list through your lab distribution's trusted wordlists package. Extract it in the working directory if it is installed as `rockyou.txt.gz`. |
| 08 | `sponsors.txt` and `task8_wordlist.txt` | Scrape the assigned sponsor page with CeWL, then run the [repeat generator](../scripts/README.md#task-08--repeated-word-candidates). The path and options are in [Task 08](../tasks/task-08.md). |

The original Mentalist exports match the corresponding upstream files line for line after normalizing line endings. To reproduce the exports from a local Mentalist checkout, set `MENTALIST_DIR` to its root and run these commands in the working directory.

```bash
tr -d '\r' < "$MENTALIST_DIR/mentalist/data/Common_Names_Men.txt" > wordlist.txt
tr -d '\r' < "$MENTALIST_DIR/mentalist/data/Common_Names_Women.txt" > women.txt
```

For reproducibility, the Mentalist files were checked against revision `8223d8eafb9a5ffe7ca1151dbe6cc076bd0018f4`. The room directory carries the six original name variants, and the table gives the upstream or lab source for the other wordlists. [Mentalist source and license](https://github.com/sc0tfree/mentalist/tree/8223d8eafb9a5ffe7ca1151dbe6cc076bd0018f4) · [SecLists](https://github.com/danielmiessler/SecLists) · [Kali wordlists package](https://www.kali.org/tools/wordlists/)
