# Blue

[![Open the Blue room on TryHackMe](https://img.shields.io/badge/TryHackMe-Blue-222A3C?style=for-the-badge&logo=tryhackme&logoColor=A2E92E&labelColor=1C222F)](https://tryhackme.com/room/blue)

Blue starts with a Windows host exposing Microsoft file-sharing services. The room follows the impact of an unpatched SMBv1 service from the first network scan through checks of the Windows session, password recovery, and access to files. Start the room machine and wait for it to display its current address. [TryHackMe Blue](https://tryhackme.com/room/blue)

[Recon](#task-1-recon) · [Gain Access](#task-2-gain-access) · [Escalate](#task-3-escalate) · [Cracking](#task-4-cracking) · [Find flags](#task-5-find-flags)

## Task 1 Recon

The first clue was the set of open TCP ports below 1,000. The Nmap capture shows **three**.

| Port | Nmap service | What the result indicates |
| --- | --- | --- |
| `135/tcp` | `msrpc` | Windows RPC endpoint mapping. |
| `139/tcp` | `netbios-ssn` | NetBIOS Session Service, which can carry SMB traffic. |
| `445/tcp` | `microsoft-ds` | SMB over TCP, the file-sharing service relevant to this room. |

![Nmap reports TCP ports 135, 139, and 445 open](images/nmap-ports.png)

To recheck these observed services, enter the address assigned to your own room machine when the terminal waits for input.

```bash
read -r LAB_HOST
nmap -sT -sV -p 135,139,445 "$LAB_HOST"
```

- `read -r LAB_HOST` reads the address into a shell variable and keeps the input literal.
- `nmap` checks the host stored in `LAB_HOST`. `-sT` attempts ordinary TCP connections, `-sV` probes open ports to identify the services, and `-p` checks the three ports in the capture. [Nmap service and version detection](https://nmap.org/book/man-version-detection.html)

The open SMB port gave me a service to investigate. The SMB-specific scanner result then reported **MS17-010** and marked the host `VULNERABLE`. The capture lists `CVE-2017-0143`, one of several SMB vulnerabilities Microsoft addresses in MS17-010. EternalBlue is commonly associated with another CVE covered by that bulletin, `CVE-2017-0144`. [Microsoft MS17-010 bulletin](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-010)

![The SMB vulnerability check reports MS17-010, state VULNERABLE, and CVE-2017-0143](images/ms17-010-finding.png)

## Task 2 Gain Access

This task demonstrates what the SMB vulnerability can mean in practice. The successful capture reports an opened command shell, followed by a Windows banner showing version `6.3.9600`. Microsoft lists version `6.3` for both Windows 8.1 and Windows Server 2012 R2. [Microsoft Windows version table](https://learn.microsoft.com/en-us/windows/win32/sysinfo/operating-system-version)

![The successful command shell shows Microsoft Windows version 6.3.9600](images/windows-session.png)

### Check the VPN interface for LHOST

I had trouble identifying the local address while using the TryHackMe VPN from my own machine. `LHOST` refers to the local connection address. With the TryHackMe OpenVPN profile on Linux, the lab-facing address usually belongs to `tun0`. The room page displays the address of the remote Windows host. [TryHackMe VPN access](https://tryhackme.com/access)

```bash
ip -br a
ip -br -4 addr show dev tun0
ip route get "$LAB_HOST"
```

- `ip -br a` uses the brief output format. `a` is short for `address`. Look for the tunnel interface and its assigned address.
- `ip -br -4 addr show dev tun0` shows just the IPv4 details for `tun0`. The IPv4 address appears before the slash and prefix length. Use the interface name from the first command if your tunnel has a different name.
- `ip route get "$LAB_HOST"` asks Linux which route it would take to the room machine. It uses the same `LAB_HOST` variable from Task 1. Read `dev` for the selected interface and `src` for the local source address. [Linux ip manual](https://man7.org/linux/man-pages/man8/ip.8.html)

If the tunnel is missing, check that OpenVPN is connected in the Linux environment running your tools. A host and its guest VM have separate network interfaces and routes. TryHackMe’s browser AttackBox uses its own network connection.

## Task 3 Escalate

The room introduces Meterpreter as a session with additional ways to inspect the Windows host. The checkpoint here is the account the current shell runs under. I checked the effective identity from the Windows command prompt.

```cmd
whoami
```

`whoami` prints the current security identity. The result was `NT AUTHORITY\SYSTEM`, the built-in LocalSystem account. That establishes the local privileges already available to the shell at the time of the check. [Microsoft whoami documentation](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)

![The Windows command prompt reports the LocalSystem identity after whoami](images/windows-identity.png)

## Task 4 Cracking

This task uses a Windows local-account password hash to demonstrate offline password auditing. John the Ripper compares hashes derived from candidate passwords against the test hash. The comparison runs locally, outside the sign-in path that enforces lockout and throttling.

The final result reads `1 password hash cracked, 0 left`. It records one recovery for the entry tested in that run. [John the Ripper](https://www.openwall.com/john/)

![John the Ripper summary reports one password hash cracked and zero left](images/password-audit-result.png)

## Task 5 Find flags

The three flags check access to different parts of the Windows filesystem. Each clue describes the kind of data to look for.

| File | What the clue points to |
| --- | --- |
| `flag1.txt` | The top level of the Windows system volume. |
| `flag2.txt` | Windows configuration related to local account data. |
| `flag3.txt` | Files a user keeps in an administrator profile. |

![Cropped evidence for flag1.txt, flag2.txt, and flag3.txt](images/flag-files.png)

## Lessons learned

- A reachable file-sharing port establishes exposure. The SMB-specific finding is the evidence that ties the host to MS17-010.
- The VPN interface and the route to the lab host show which address Linux will use on the lab network. Checking both resolves ambiguity when a workstation has several active interfaces.
- A shell identity check puts the impact in context. A LocalSystem session can reach sensitive material on the host, and possession of a password hash creates a separate offline recovery risk.
- Apply security updates, remove SMBv1 where dependencies allow, and limit SMB access to the systems that need it. [Microsoft SMB configuration guidance](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)

## Conclusion

The Blue captures tie a vulnerable SMB service to a Windows command session running as LocalSystem, a recovered lab password, and three filesystem checkpoints.

## Reference comparison

The five task headings match the archived room, Utkarsh Rai’s *TryHackMe: Blue* in InfoSec Write-ups, and Ahmedkhaled’s *TryHackMe — Blue WriteUp with Answers* on Medium. Rai’s walkthrough also identifies MS17-010 and discusses the `tun0` interface for VPN users. [Archived TryHackMe Blue room](https://web.archive.org/web/20260519065516/https://tryhackme.com/room/blue)
