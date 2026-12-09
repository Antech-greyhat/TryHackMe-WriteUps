# Simple CTF

[TryHackMe room](https://tryhackme.com/room/easyctf)

![Simple CTF room overview on TryHackMe](./screenshots/room-intro.png)

## Introduction

Simple CTF is a beginner Linux security lab. The room starts with a network service inventory and follows a vulnerable content management system, an SSH session, and a sudo policy that grants root access. The screenshots follow that sequence. Publication copies crop or cover IP addresses, sign-in details, and flag values.

[Service discovery](#1-service-discovery) · [Web application identification](#2-web-application-identification) · [Vulnerability assessment](#3-vulnerability-assessment) · [SSH access and account inventory](#4-ssh-access-and-account-inventory) · [Privilege escalation](#5-privilege-escalation)

| Tool | Role in the room |
| --- | --- |
| Nmap | Inventory reachable TCP services and read their version fingerprints. |
| Web browser | Inspect the Apache default page and identify the CMS from its branding. |
| Gobuster | Discover a web directory through its HTTP response. |
| SearchSploit and Exploit Database | Match the CMS to a catalog entry and identify its CVE. |
| OpenSSH | Record the SSH authentication outcome and Linux session banner. |
| `ls` and `whoami` | Inspect home-directory entries and confirm the current user. |
| `sudo -l` | Inspect the commands permitted by the active sudo policy. |
| Vim | The interactive editor covered by the root-level sudo rule. |

## Task 1 — Simple CTF

The room supplies a Linux machine and asks about its services, the affected web application, the resulting access, and the privilege boundary. Start the machine from the room page and use the AttackBox or the TryHackMe VPN to reach the lab network. The room panel provides the address of the current machine.

![Room questions for the service inventory and web vulnerability](./screenshots/task-01-room-questions.png)

### 1. Service discovery

The two Nmap excerpts record three open TCP services. FTP and HTTP are the two listeners below port 1000. The version fingerprint identifies the service on TCP 2222 as OpenSSH.

```text
PORT      STATE  SERVICE  VERSION
21/tcp    open   ftp      vsftpd 3.0.3
80/tcp    open   http     Apache httpd 2.4.18 (Ubuntu)
2222/tcp  open   ssh      OpenSSH 7.2p2 (Ubuntu)
```

![Nmap output showing FTP on TCP 21 and HTTP on TCP 80](./screenshots/task-01-nmap-services.png)

![Separate Nmap result identifying OpenSSH on TCP 2222](./screenshots/task-01-nmap-ssh.png)

### 2. Web application identification

The browser displayed the Apache2 Ubuntu default page at the site root. That response confirmed the HTTP service was reachable and provided an initial view of the site.

![Apache2 Ubuntu default page at the site root](./screenshots/task-01-apache-default-page.png)

Gobuster reported an HTTP `301 Moved Permanently` for `/simple`. The redirect led to the slash-terminated version of that directory. Opening the resulting page revealed CMS Made Simple branding and a News section.

![Gobuster result showing an HTTP 301 for the CMS directory, with the redirect URL covered](./screenshots/task-01-content-discovery.png)

![CMS Made Simple home page with the product branding visible](./screenshots/task-01-cms-homepage.png)

### 3. Vulnerability assessment

The SearchSploit result associates CMS Made Simple with SQL injection. The corresponding database record identifies **CVE-2019-9053**. NVD describes an unauthenticated, blind, time-based SQL injection in the News module of CMS Made Simple 2.2.8. [NVD record](https://nvd.nist.gov/vuln/detail/CVE-2019-9053)

![SearchSploit result title for CMS Made Simple SQL injection](./screenshots/task-01-vulnerability-catalog.png)

![CVE-2019-9053 identifier from the vulnerability catalog record](./screenshots/task-01-cve-record.png)

In a blind injection, differences in response time can reveal whether a database condition is true even when the response contains no query results. In this room, the vulnerable CMS exposed credential material. Keeping application and OS credentials independent limits the impact of a web-layer disclosure.

### 4. SSH access and account inventory

The lab associates the CMS credential disclosure with SSH access on TCP 2222. The original terminal capture records a rejected password attempt followed by an Ubuntu 16.04.6 LTS login banner. LaGelee’s Simple CTF notes in `Writeups-for-all` also document the credential reuse between the CMS and SSH.

![Ubuntu welcome banner from the authenticated SSH session](./screenshots/task-01-ssh-session.png)

The first home-directory listing shows the room’s `user.txt` marker. The listing of `/home` also shows a second directory, `sunbath`. A home-directory listing captures what is present on disk. On a managed host, the account database is the source to check for a corresponding account and its login settings.

![User home-directory listing showing user.txt](./screenshots/task-01-user-evidence.png)

![Home-directory listing showing the second directory, sunbath](./screenshots/task-01-home-inventory.png)

### 5. Privilege escalation

The `sudo -l` capture shows that the logged-in user could run Vim as `root` under a `NOPASSWD` rule. Vim is an interactive editor with capabilities beyond editing a selected file. Granting it as root gives the editor those privileges and makes the sudo rule a path across the user-to-root boundary. The final `whoami` capture confirms the elevated session ran as `root`.

![Sudo policy granting Vim as root without a password](./screenshots/task-01-sudo-policy.png)

![Terminal output confirming root as the current user](./screenshots/task-01-root-identity.png)

On an administered Linux host, list the effective sudo privileges for the account under review and validate the policy files after editing them.

```bash
sudo -l
sudo visudo -c
```

## Lessons Learned

| Finding | Defensive action |
| --- | --- |
| The HTTP root served a default page while the CMS was reachable beneath it. | Inventory application routes and components alongside listening ports. |
| The News module exposed a database query through response timing. | Upgrade CMS Made Simple to a supported release. Use parameterized queries in application code and restrict the database account’s permissions. |
| A disclosed application credential was accepted by the SSH service. | Rotate exposed credentials across affected services and prefer key-based SSH authentication. |
| The sudo policy delegated a root-capable editor. | Remove the broad Vim grant and delegate only the specific administrative operations the account needs. Review the effective rule after the change. |

## Conclusion

After remediation, verify the deployed CMS release, review SSH authentication logs for unexpected sessions, and confirm that the affected account can perform only its assigned administrative tasks.

## References

- [TryHackMe Simple CTF](https://tryhackme.com/room/easyctf)
- [Nmap service and version detection](https://nmap.org/book/man-version-detection.html)
- [Gobuster documentation](https://github.com/OJ/gobuster)
- [NVD entry for CVE-2019-9053](https://nvd.nist.gov/vuln/detail/CVE-2019-9053)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OpenSSH server configuration](https://man.openbsd.org/sshd_config)
- [sudoers manual](https://www.sudo.ws/docs/man/sudoers.man/)
