# TryHackMe Write-Ups

[![TryHackMe platform](https://img.shields.io/badge/Platform-TryHackMe-c11111?logo=tryhackme&logoColor=white)](https://tryhackme.com/)
![Cybersecurity labs](https://img.shields.io/badge/Focus-Cybersecurity%20Labs-212c42)

I use this repository to document my TryHackMe labs. Each write-up records the commands I ran, the evidence I checked, and the attempts that changed my approach.

## Room directory

| Room | Category | Status | Write-up |
| --- | --- | --- | --- |
| Brute It | Enumeration / Password Cracking | Completed | [Brute It](./bruteit/README.md) |
| Crack the Hash Level 2 | Cryptography / Password Cracking | Completed | [Crack the Hash Level 2](./crash%20the%20hash2/README.md) |

## Technical focus and tools

| Area | Tools and resources used |
| --- | --- |
| Service and web enumeration | Nmap, Gobuster, browser developer tools |
| Authentication and password recovery | Hydra, OpenSSH, John the Ripper, Hashcat |
| Wordlist preparation | Mentalist, SecLists, RockYou, CeWL, Python |
| Linux privilege escalation | Shell utilities and permission checks |

## Documentation standards

- Include the challenge clues and explain how they informed the approach.
- Show commands with the corresponding terminal output or screenshots.
- Record failed attempts when they explain a correction.
- Link to source material and the tools used.

## Repository layout

Each room has a `README.md` at the top of its directory. Rooms with multiple exercises may also include task pages and separate directories for screenshots and supporting files.

Crack the Hash Level 2 includes Python candidate generators, John the Ripper and Hashcat rules, and instructions for obtaining or generating the wordlists. [Scripts](./crash%20the%20hash2/scripts/README.md) · [Rules](./crash%20the%20hash2/rules/README.md) · [Wordlists](./crash%20the%20hash2/wordlists/README.md)

## Authorized use

These write-ups document TryHackMe training labs. Use the techniques only on systems you own or have permission to assess.

## Author

Maintained by Antech. [GitHub](https://github.com/Antech-greyhat)
