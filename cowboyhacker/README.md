# Bounty Hacker | TryHackMe Write-up

![The TryHackMe banner for Bounty Hacker](images/room-banner.png)

*The Cowboy Bebop-themed room gives a 45-minute estimate.*

**By Antech** · **Enumeration / Linux Privilege Escalation**

## Room introduction

Bounty Hacker asks you to identify the services on a lab machine, determine who wrote a task list, and find two flags. The flags are tokens that the room uses to verify access as an ordinary user and as root. This write-up follows the evidence from the first service scan through both flag checks.

## Tools and connection

Deploy the target from the TryHackMe room. You can reach its assigned IP address from the browser-based AttackBox or from your own machine over the TryHackMe VPN. `ROOM_IP` stands for that session-specific address. The published captures mask session addresses, answer values, credentials, and the arguments used for password guessing and starting the privileged shell.

| Tool | How I used it |
| --- | --- |
| Nmap | Identified open TCP ports and the services listening on them. |
| Firefox | Checked the page served over HTTP. |
| FTP client | Checked anonymous access and inspected the files available to that session. |
| Hydra | Tested whether a candidate from the exposed wordlist was accepted by SSH. |
| OpenSSH | Confirmed the account could start a remote shell. |
| Linux shell utilities and `sudo` | Inspected files, reviewed the account's delegated privileges, and verified the effective user. |

## Walkthrough

### 1. Identify the exposed services

I ran `nmap -sS -sV -Pn ROOM_IP` to see which services were reachable on the assigned machine.

| Option | What it does |
| --- | --- |
| `-sS` | Sends raw TCP SYN probes. A SYN/ACK indicates an open port and a reset indicates a closed port. This scan type requires raw-packet privileges. |
| `-sV` | Probes open ports to identify their services and versions. |
| `-Pn` | Skips Nmap's host discovery stage and scans the supplied address as an online target. |

| Open port | Service identification |
| --- | --- |
| `21/tcp` | FTP, vsftpd 3.0.5 |
| `22/tcp` | SSH, OpenSSH 8.2p1 Ubuntu 4ubuntu0.13, protocol 2.0 |
| `80/tcp` | HTTP, Apache httpd 2.4.41 on Ubuntu |

![Nmap scan showing three open ports with service versions and the target address masked](images/exposed-services.png)

*The scan also recorded 967 filtered ports that did not respond and 30 closed ports that returned resets.*

I opened the HTTP service in Firefox. The page contained dialogue from the crew, and Jet's message confirmed the objective of gaining root access. The next lead came from the files served over FTP.

![The HTTP landing page showing the crew dialogue with the address masked](images/http-story-page.png)

*Firefox marked the page as “Not Secure” because it was served over plain HTTP.*

### 2. Check anonymous FTP access

The `ftp` client received a `220` greeting identifying vsftpd. FTP stands for File Transfer Protocol. Anonymous FTP uses a shared identity, commonly named `anonymous`, to access files that a server makes public. The client reported a UNIX remote system and selected binary mode, which transfers file bytes without text conversion.

![FTP greeting and successful anonymous login](images/anonymous-ftp-login.png)

*The server returned `230 Login successful` directly after the anonymous username.*

### 3. Inspect the FTP files and identify the account clue

The FTP directory listing showed `task.txt` and `locks.txt`. The first was a short note with two tasks, “Protect Vicious” and “Plan for Red Eye pickup on the moon.” A signature on the last line provided a likely Linux account name. SSH was already visible in the Nmap results, so the signature gave me a concrete hypothesis about whose login to check. The successful SSH session later confirmed the match.

| FTP client command | What it showed |
| --- | --- |
| `ls` | Listed the contents of the current remote directory, including each file's mode, owner, and size. |
| `less task.txt` | Displayed the remote note in a pager, including its sign-off. |
| `less locks.txt` | Previewed a list of candidate strings, one per line. |
| `get locks.txt` | Saved the remote file as `locks.txt` in the client's current local directory. |

![The FTP directory listing and task note with the signature masked](images/ftp-listing-and-task-note.png)

*The listing shows both files owned by `ftp:ftp`. It records `locks.txt` at 418 bytes and `task.txt` at 68 bytes.*

![The FTP pager command for locks.txt with the candidate strings masked](images/ftp-locks-preview.png)

*The entries used variations in capitalization, digits, and symbols, which made the file look like a password wordlist.*

![The FTP transfer log confirming a completed 418-byte download of locks.txt](images/ftp-locks-transfer.png)

*The server accepted active-mode `PORT` with `200`, opened a binary data connection with `150`, and completed the transfer with `226`. Its suggestion to use passive mode was advisory.*

### 4. Read the Hydra result

Hydra 9.7 tested the candidate account against the SSH service using `locks.txt` as the password source. It held the account name fixed and the log counted 26 candidate combinations. This was online password guessing because the SSH server evaluated the authentication attempts.

| Log entry | What it means |
| --- | --- |
| `1 of 1 target successfully completed, 1 valid password found` | Hydra reported a successful authentication for one candidate. |
| Parallel-task warning | Hydra warned that SSH servers can limit simultaneous connections. |
| Restore-file warning | Hydra said one final worker thread had yet to finish when it wrote its restore state. |
| `1 target did not resolve or could not be connected` and `0 target did not complete` | The same log contains a connection error and a completion summary. The separate interactive SSH login was the check that resolved whether the credential worked. |

![Hydra output showing 26 candidate combinations, one valid password, and connection warnings](images/ssh-password-audit-result.png)

*The result row preserves the service and masks the connection details and credential.*

### 5. Confirm SSH access and read the user flag

SSH (Secure Shell) provides an encrypted remote terminal. On the first OpenSSH connection, the client displayed an unfamiliar ED25519 host key, which identifies the server. I accepted it in the lab and the client saved it to its known-hosts list. The account password prompt followed, and the Ubuntu 20.04.6 LTS welcome banner and working shell confirmed that the password was accepted. The client warned that the session lacked post-quantum key exchange, and Ubuntu reported a failed release-metadata request. The session remained usable.

![OpenSSH first-connection prompts followed by an Ubuntu welcome banner and pwd result](images/ssh-session.png)

*The remote `pwd` command reported the account's `Desktop` directory under `/home`.*

I used `ls` to list the files in that directory and `cat user.txt` to read the user flag.

![Remote shell listing user.txt and displaying its redacted content](images/user-flag-verification.png)

*The first flag was readable from the ordinary user's shell.*

### 6. Review the account's sudo permissions

I ran `sudo -l` to list what the current account was allowed to execute through `sudo`. The listing prompted for the logged-in account's password and showed this rule.

```text
(root) /bin/tar
```

The `(root)` field specifies the account the command runs as. The policy names the binary and leaves its arguments unrestricted. The displayed defaults include `env_reset`, which starts the command with a minimal environment, `secure_path`, which supplies its `PATH`, and `mail_badpass`, which enables mail notification for an incorrect password.

### 7. Explain why the tar grant allowed root access

GNU `tar` processes archive data in records. Its checkpoint feature lets it perform an action as it processes those records, including starting a child process. The captured run triggered a checkpoint action that started a shell. Since `sudo` ran the archive process as root, the shell inherited its effective privileges. GTFOBins is a reference for identifying Unix utilities whose features can bypass restrictions when their permissions are too broad.

The archive warning about removing a leading slash describes how `tar` stores member names. I ran `whoami` in the resulting shell and it returned `root` as the effective user. That name corresponds to UID `0`, Linux's numeric identifier for the root account.

![sudo -l granting root execution of bin tar followed by whoami returning root](images/sudo-policy-and-root-identity.png)

*The same capture shows the unrestricted grant and the effective-user check. The invocation between them is masked.*

### 8. Read the root flag

| Command | What it did |
| --- | --- |
| `cd /root` | Changed the working directory to root's home. |
| `ls` | Listed `root.txt` and `snap` in that directory. |
| `cat root.txt` | Read the final flag from the elevated session. |

![Root shell listing the contents of root's home and reading root.txt with its value masked](images/root-flag-verification.png)

*The final flag was read after the shell's effective user had been verified.*

## Answer verification

![TryHackMe marking all seven Bounty Hacker prompts correct with the answer text masked](images/room-questions.png)

*The room accepted the service and account answers, the password, and both flags.*

Unverified details include the original lab connection method, the FTP directory path or navigation beyond the listing, a separate local download of `task.txt`, independent verification of the SSH host-key fingerprint, and the cause of Hydra's connection error or any retry.

## Lessons learned and remediation

- **Limit anonymous file access.** Disable anonymous FTP when it serves no public purpose. Where public access is necessary, export only approved, read-only content. Use authenticated, encrypted file transfer for internal material and keep credential-related files out of public directories.
- **Protect remote logins.** Rotate exposed passwords. Prefer SSH keys and disable password login once replacement access is verified. Monitor SSH authentication failures and apply controls that limit repeated guesses.
- **Delegate a specific task.** Remove the unrestricted root `tar` grant. If backup work needs delegation, use a root-owned job with fixed locations and options. Audit other sudo rules for commands that can start processes, load configuration, or access files outside their intended scope.

## Conclusion

Anonymous FTP exposed an account clue and a wordlist containing a valid SSH password. The SSH account's unrestricted sudo grant gave a general-purpose archive tool root privileges, which the shell inherited. Correcting the file exposure, SSH authentication policy, and sudo delegation addresses each part of that chain.

## References

- Room objective and exercise questions. [TryHackMe Bounty Hacker](https://tryhackme.com/room/cowboyhacker?ref=blog.tryhackme.com)
- TCP scanning, version detection, and host discovery options. [Nmap Reference Guide](https://nmap.org/book/man.html)
- FTP commands, reply codes, and anonymous access. [FTP (RFC 959)](https://datatracker.ietf.org/doc/html/rfc959) · [How to Use Anonymous FTP (RFC 1635)](https://datatracker.ietf.org/doc/html/rfc1635)
- Password guessing and controls for repeated authentication attempts. [MITRE ATT&CK Password Guessing](https://attack.mitre.org/techniques/T1110/001/) · [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- SSH administration and the key-exchange warning. [Ubuntu OpenSSH Server Guide](https://ubuntu.com/server/docs/how-to/security/openssh-server/) · [OpenSSH post-quantum cryptography](https://www.openssh.org/pq.html)
- Command matching and effective-user verification. [sudoers manual](https://www.sudo.ws/docs/man/sudoers.man/) · [GNU Coreutils whoami documentation](https://www.gnu.org/software/coreutils/manual/html_node/whoami-invocation.html)
- Archive behavior and security-relevant capabilities of common Unix utilities. [GNU tar manual](https://www.gnu.org/software/tar/manual/) · [GTFOBins](https://gtfobins.org/)
