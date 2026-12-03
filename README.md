# TryHackMe Write-Ups

![TryHackMe](https://img.shields.io/badge/TryHackMe-Cybersecurity%20Labs-red?style=for-the-badge&logo=tryhackme&logoColor=white)
![Penetration Testing](https://img.shields.io/badge/Focus-Penetration%20Testing-1677ff?style=for-the-badge&logo=kalilinux&logoColor=white)
![Active Learning](https://img.shields.io/badge/Status-Active%20Learning-16a34a?style=for-the-badge&logo=github&logoColor=white)

[![GitHub](https://img.shields.io/badge/GitHub-Antech--greyhat-181717?style=flat-square&logo=github)](https://github.com/Antech-greyhat)
![Markdown](https://img.shields.io/badge/Documentation-Markdown-blue?style=flat-square&logo=markdown)
![Linux](https://img.shields.io/badge/Platform-Linux-black?style=flat-square&logo=linux)
![Python](https://img.shields.io/badge/Scripting-Python-3776AB?style=flat-square&logo=python&logoColor=white)

---

## `$ whoami`

A collection of practical cybersecurity write-ups documenting my journey through [TryHackMe](https://tryhackme.com/).

This repository serves as a technical learning journal and reference library, documenting hands-on security exercises, investigations, methodologies, tools, custom scripts, and lessons learned.

The objective is not simply to complete rooms or obtain flags. It is to understand the techniques, investigate why they work, reproduce the results, and document the entire learning process.

**Learn by doing. Understand by investigating. Document everything.**

## Repository Objectives

- Develop practical penetration testing and ethical hacking skills.
- Understand networking, Linux, cryptography, web security, and system vulnerabilities.
- Document security tools, commands, techniques, and workflows.
- Build custom Python scripts and automation utilities.
- Preserve troubleshooting experiences and failed approaches.
- Maintain reproducible technical documentation.
- Build a searchable knowledge base for continuous cybersecurity learning.

## Room Directory

Each room has its own directory containing the relevant walkthroughs, screenshots, scripts, and supporting resources.

| Room | Category | Status | Write-up |
| --- | --- | :---: | --- |
| Brute It | Enumeration / Password Cracking | Completed | [Brute It write-up](./bruteit/README.md) |
| Crack the Hash Level 2 | Cryptography / Password Cracking | Completed | [Crack the Hash Level 2 write-up](./crash%20the%20hash2/README.md) |
| *More rooms coming* | — | — | — |

> Room documentation is added and updated as I progress through TryHackMe.

## Technical Focus

The challenges documented here cover different areas of cybersecurity.

![Networking](https://img.shields.io/badge/Networking-0A66C2?style=flat-square&logo=cisco&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Cryptography](https://img.shields.io/badge/Cryptography-6A5ACD?style=flat-square&logo=letsencrypt&logoColor=white)
![Web Security](https://img.shields.io/badge/Web%20Security-FF7139?style=flat-square&logo=firefoxbrowser&logoColor=white)
![Password Auditing](https://img.shields.io/badge/Password%20Auditing-333333?style=flat-square&logo=keycdn&logoColor=white)
![Reconnaissance](https://img.shields.io/badge/Reconnaissance-1677FF?style=flat-square&logo=target&logoColor=white)
![Privilege Escalation](https://img.shields.io/badge/Privilege%20Escalation-8B0000?style=flat-square&logo=hackthebox&logoColor=white)
![Python Automation](https://img.shields.io/badge/Python%20Automation-3776AB?style=flat-square&logo=python&logoColor=white)

Topics will vary depending on the room and its learning objectives.

## Tools & Technologies

The following tools and technologies are used across different labs. Not every room requires every tool.

| Area | Tools / Technologies |
| --- | --- |
| Operating Systems | Kali Linux, Linux, Windows |
| Network Analysis | Nmap, Wireshark |
| Web Security | Burp Suite, browser developer tools |
| Password Auditing | John the Ripper, Hashcat |
| Authentication | Hydra, OpenSSH |
| Enumeration | Gobuster, FFUF, Netcat |
| Exploitation | Metasploit Framework |
| Scripting | Python, Bash, PowerShell |
| Supporting Resources | Mentalist, SecLists, RockYou, CeWL, custom wordlists |

![Kali Linux](https://img.shields.io/badge/Kali_Linux-557C94?style=flat-square&logo=kalilinux&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-121011?style=flat-square&logo=gnubash&logoColor=white)
![Nmap](https://img.shields.io/badge/Nmap-214478?style=flat-square)
![Burp Suite](https://img.shields.io/badge/Burp_Suite-FF6633?style=flat-square&logo=burpsuite&logoColor=white)
![Metasploit](https://img.shields.io/badge/Metasploit-2596CD?style=flat-square&logo=metasploit&logoColor=white)
![Hashcat](https://img.shields.io/badge/Hashcat-333333?style=flat-square)
![John the Ripper](https://img.shields.io/badge/John_the_Ripper-333333?style=flat-square)

## Documentation Standards

Every room follows a consistent documentation approach while allowing flexibility for different challenge types.

| Step | Section | What it covers |
| --- | --- | --- |
| 01 | Challenge Context | Introduction to the room, objectives, and relevant challenge information. |
| 02 | Advice & Hints | Original challenge clues, screenshots, and technical interpretation. |
| 03 | Initial Analysis | Investigation of the target, hash identification, services, technologies, and potential attack vectors. |
| 04 | Methodology | Explanation of the selected approach and the reasoning behind technical decisions. |
| 05 | Execution | Actual commands, configurations, scripts, and procedures used during the investigation. |
| 06 | Results & Verification | Evidence of successful execution and verification of the findings. |
| 07 | Troubleshooting | Failed attempts, errors, unexpected behavior, corrections, and alternative approaches. |
| 08 | Lessons Learned | Important technical concepts and practical knowledge gained. |
| 09 | References | Official documentation, tool references, and relevant technical resources. |

## Repository Organization

A typical room directory follows this structure:

```text
room-name/
├── README.md
├── tasks/
│   ├── task-01.md
│   ├── task-02.md
│   └── ...
├── screenshots/
│   ├── task-01/
│   ├── task-02/
│   └── ...
├── scripts/
│   └── ...
└── wordlists/
    └── README.md
```

Directories are included where necessary. Each room maintains its own supporting material to keep the repository organized and easy to navigate.

## Custom Scripts & Resources

Some challenges require custom tooling beyond standard security utilities.

Where applicable, this repository includes:

- Python automation and utility scripts.
- Custom wordlist generators.
- Password mutation rules.
- Supporting configurations.
- Reusable commands and technical notes.

Scripts are maintained as actual source files whenever possible, rather than only as screenshots or copied terminal output.

Large generated wordlists and third-party resources are documented separately when redistribution is inappropriate or unnecessary.

Crack the Hash Level 2 includes Python candidate generators, John the Ripper and Hashcat rules, and instructions for obtaining or generating wordlists. [Scripts](./crash%20the%20hash2/scripts/README.md) · [Rules](./crash%20the%20hash2/rules/README.md) · [Wordlists](./crash%20the%20hash2/wordlists/README.md)

## Documentation Philosophy

**Reproducibility over shortcuts. Understanding over memorization. Evidence over assumptions.**

The write-ups aim to preserve the actual problem-solving process, including unsuccessful attempts and the corrections that eventually led to a solution.

Commands and results are documented from practical execution. External resources are credited, and uncertain findings are not presented as verified facts.

## Disclaimer

This repository is intended for educational purposes, authorized cybersecurity training, and responsible security research.

All practical exercises should be performed only in designated training environments or against systems for which explicit authorization has been granted.

The author does not endorse unauthorized access, malicious activity, or misuse of the techniques documented here.

---

## Author

**Antech**

[![GitHub](https://img.shields.io/badge/GitHub-Antech--greyhat-181717?style=flat-square&logo=github)](https://github.com/Antech-greyhat)
[![TryHackMe](https://img.shields.io/badge/TryHackMe-Platform-red?style=flat-square&logo=tryhackme&logoColor=white)](https://tryhackme.com/)

*Documenting the process. Understanding the techniques. Building practical security skills.*

---

*Maintained by Antech · TryHackMe Write-Ups*
