# Bolt | TryHackMe Write-up

![TryHackMe room banner for Bolt with the tagline A hero is unleashed](images/room-banner.png)

**By Antech** · **Web security**

## Room introduction

Bolt is a TryHackMe lab about a content management system (CMS), the software used to publish and manage a website. The lab asks you to identify the web service and CMS release, investigate an authenticated remote code execution flaw, and submit a flag. Authenticated remote code execution means a signed-in account can make the server run code. A flag is the text token the room accepts as proof of the result. [Bolt on TryHackMe](https://tryhackme.com/room/bolt)

## Task 1. Connect to the lab

Start the lab machine and give it the three to four minutes the room briefing recommends. Copy the machine IP displayed for your current session. TryHackMe’s browser-based AttackBox already has a route to the lab network. For a local Linux machine, connect through TryHackMe’s OpenVPN service. The deployment screenshot shows the lab machine on and the AttackBox off.

![Task 1 deployment screen showing the lab machine on and the AttackBox off](images/lab-setup.png)

### Tools used

| Tool | Role in the lab |
| --- | --- |
| OpenVPN and Linux `ip` | Connect to the lab network, identify the local tunnel address, and check the route to the lab machine. |
| Nmap | Identify listening services and record the software reported by those services. |
| Web browser | Inspect public posts, the Bolt sign-in form, and the authenticated dashboard. |
| Exploit Database and Metasploit | Compare the installed release with records of the known issue and review the lab test result. |
| Linux shell | Confirm which account the captured session ran as and read the flag file. |

### Check the VPN on Linux

Download your OpenVPN profile from TryHackMe’s Access page. Open a terminal in the download folder and run the OpenVPN command below with your profile filename. After it reports `Initialization Sequence Completed`, leave that terminal running and run the two `ip` checks in a second terminal. [TryHackMe Access](https://tryhackme.com/access) · [TryHackMe VPN guide for Linux and Mac](https://help.tryhackme.com/en/articles/6496038-connecting-to-openvpn-on-linux-and-mac)

| Command | What to check |
| --- | --- |
| `sudo openvpn --config ./tryhackme.ovpn` | Replace `tryhackme.ovpn` with the downloaded profile filename. |
| `ip -br a` | Find the VPN interface, usually `tun0`, and its IPv4 address. The number after the slash is the network prefix length. |
| `ip route get ROOM_IP` | Replace `ROOM_IP` with the room’s machine IP. The `dev` field shows the interface Linux will use and `src` shows the local source address it selected. |

`RHOST` or `RHOSTS` is the remote address, which is the machine IP shown by the room. `LHOST` is the address on your side of that connection. On a local OpenVPN setup, check that `dev` names the tunnel, usually `tun0`, and read its local IPv4 address from `src`. If the route uses your regular Wi-Fi or Ethernet interface, recheck the VPN connection and the current room IP.

<details>
<summary>Remote and local address labels in the captured session</summary>

![The Metasploit options display identifying RHOSTS as the target host](images/metasploit-remote-host-option.png)

![RHOSTS and LHOST shown on separate lines with both addresses obscured](images/metasploit-endpoints.png)

</details>

## Task 2. Trace the clues and verify the result

### 1. Identify the web application

Nmap reported SSH and two HTTP services. One HTTP response carried the Apache default page title. The other reported Bolt in the `http-generator` field, which agreed with the branding on the website. The generator field helped tie the service to the CMS.

![Nmap service results showing SSH, Apache, and an HTTP response identifying Bolt](images/nmap-services.png)

<details>
<summary>Bolt public homepage</summary>

![The public homepage with the Bolt branding and A hero is unleashed tagline](images/public-homepage.png)

</details>

### 2. Review the public posts and the version evidence

An introductory post disclosed a CMS username. A separate message addressed to IT contained a plaintext password. A search for the Bolt sign-in page led to the form shown in the browser capture. The authenticated **All users** screen provides evidence of an administrator session. Its lower-left footer displays the installed version.

![The authenticated Bolt user list and version footer with account details, session address, and version obscured](images/cms-users-and-footer.png)

<details>
<summary>Public posts and the sign-in form</summary>

![The introductory post with the username obscured](images/public-username-note.png)

![An IT message with the plaintext password obscured](images/public-password-note.png)

![The Bolt sign-in form with both fields obscured](images/cms-login.png)

</details>

### 3. Compare the installed release with the research

The Exploit Database entry describes authenticated remote code execution in an earlier Bolt CMS release. The Metasploit result references that earlier release as well. Those records identified the issue to investigate. The shell capture below supplies evidence of the effect on the release installed in the lab.

<details>
<summary>Exploit Database and Metasploit research</summary>

![The Exploit Database record for an earlier Bolt release with its identifiers obscured](images/previous-release-record.png)

![The Metasploit matching result with the module path and version obscured](images/metasploit-match.png)

</details>

### 4. Verify the session and the flag

The console recorded an open command shell. The CMS dashboard showed an application role, and the shell’s `whoami` output established the Linux identity for that session.

| Command in the capture | What it established |
| --- | --- |
| `whoami` | Printed `root`, the Linux administrator account. |
| `find` | Located the file named `flag.txt`. |
| `cat` | Read the flag file as text. |

![The console reports an open shell session and whoami returns root](images/root-identity.png)

TryHackMe marked the Task 2 submissions correct, including the flag.

<details>
<summary>Flag recovery and TryHackMe verification</summary>

![The terminal capture showing the file search and read with the path and flag obscured](images/flag-read.png)

![Task 2 marked correct with the submitted answers obscured](images/task-2-verification.png)

</details>

## Lessons learned

- Treat credentials posted on a public site as exposed. Rotate them and review the account’s recent sign-ins.
- Record the exact deployed version and check the affected range before using a report about a different release to assess risk.
- Run a CMS under a dedicated, low-privilege account so a flaw in the application has fewer ways to affect the host.

## Conclusion

In Bolt, a publishing mistake exposed a CMS login that could reach a code execution flaw. The resulting Linux administrator session shows how those two weaknesses together turned an application-level exposure into a host-level compromise.

## References

- [Bolt on TryHackMe](https://tryhackme.com/room/bolt)
- [TryHackMe VPN guide for Linux and Mac](https://help.tryhackme.com/en/articles/6496038-connecting-to-openvpn-on-linux-and-mac)
- [Linux reference for checking routes with ip route](https://man7.org/linux/man-pages/man8/ip-route.8.html)
- [Nmap reference guide](https://nmap.org/book/man.html)
- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
