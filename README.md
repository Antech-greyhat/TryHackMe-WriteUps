# TryHackMe Write-Ups

![Platform TryHackMe](https://img.shields.io/badge/platform-TryHackMe-1b2431?logo=tryhackme&logoColor=white)
![Focus cybersecurity labs](https://img.shields.io/badge/focus-cybersecurity%20labs-0f766e)
![Format Markdown](https://img.shields.io/badge/format-Markdown-334155?logo=markdown&logoColor=white)

This repository collects practical write-ups from my TryHackMe labs. I record the clues I used, why I chose each technique, and what the terminal output demonstrated. [Antech-greyhat](https://github.com/Antech-greyhat) · [TryHackMe](https://tryhackme.com/)

## Rooms

| Room | Category | Status | Documentation |
| --- | --- | --- | --- |
| Brute It | Enumeration / Password Cracking | Completed | [Brute It write-up](./bruteit/README.md) |
| Crack the Hash Level 2 | Cryptography / Password Cracking | Completed | [Crack the Hash Level 2 write-up](./crash%20the%20hash2/README.md) |

## Technical focus and tools

- **Reconnaissance and enumeration** using Nmap, Gobuster, and browser tools.
- **Password and hash analysis** using John the Ripper, Hashcat, and standard digest utilities.
- **Candidate preparation** using Mentalist, SecLists, CeWL, and small Python 3 scripts.
- **Linux lab workflows** using shell utilities, OpenSSH, and evidence from user and privilege boundaries.

## Documentation and repository layout

Each room directory contains its main write-up under `README.md`. Larger rooms have individual task pages and separate directories for supporting resources. Write-ups use relative asset links, command blocks, and descriptive captions so the source remains usable outside GitHub.

Where the evidence is available, I include the original captures, exact results, and troubleshooting steps. Commands supplied to reproduce a run are identified separately from the original output. Room-specific scripts, rules, and directions for obtaining or generating wordlists live beside the corresponding write-up.

## Educational use

These write-ups document authorized TryHackMe lab exercises. Use the techniques only on systems you own or have permission to assess.
