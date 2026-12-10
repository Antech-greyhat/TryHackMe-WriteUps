# Blaster | TryHackMe Write-up

## Room introduction

Blaster is a Windows lab about what happens when an account secret appears on a public website and the host also has a local privilege flaw. The four tasks run from deployment through a remote session and a persistence exercise. [TryHackMe Blaster](https://tryhackme.com/room/blaster)

## Tools and connection

| Tool | Role in the room |
| --- | --- |
| OpenVPN | Routes traffic between my Linux machine and the TryHackMe lab network. |
| Nmap | Identifies reachable services and reports what it learns from their responses. |
| Gobuster | Checks how the web server responds to candidate paths. |
| Web browser | Shows the published site and the browser history left in the Windows session. |
| Remmina | Opens an interactive Windows desktop over Remote Desktop Protocol (RDP). |
| Windows Command Prompt | Reports the process identity and displays the contents of local evidence files. |
| Metasploit and PowerShell | The framework console records the delivery job and subsequent session. PowerShell is the Windows scripting environment involved in that stage. |

## Walkthrough

### Task 1 · Mission Start!

I started the Windows lab machine from the room. The capture shows the lab machine running with the browser-based AttackBox off. With my own Linux machine as the client, I used the TryHackMe VPN profile to reach the lab.

| Command | What it does |
| --- | --- |
| `sudo openvpn --config ./tryhackme.ovpn` | Starts the tunnel and installs the VPN routes. Replace `tryhackme.ovpn` with the filename of your profile from TryHackMe. Keep the process running during the lab. |
| `ip -brief address` | Shows a compact list of local interfaces and their addresses. Look for the VPN interface after OpenVPN reports that initialization is complete. |

<details>
<summary>Task 1 deployment screenshot</summary>

![Blaster setup panel showing the lab machine on and the AttackBox off](images/01-room-deployment.png)

</details>

### Task 2 · Service discovery and RDP access

Nmap reported Microsoft IIS over HTTP and Microsoft Terminal Services for RDP. HTTP exposed material a visitor could read immediately. RDP provided an interactive desktop once the lab account authenticated. I used the service responses to prioritize the web evidence before the desktop evidence. [Nmap port states](https://nmap.org/book/man-port-scanning-basics.html)

| Option or result | How I read it |
| --- | --- |
| Nmap `-sS` | Checks TCP port states using SYN probes. |
| Nmap `-sV` | Queries reachable services to identify the software answering on a port. |
| Nmap `-Pn` | Skips the initial host discovery check and treats the specified host as reachable for scanning. |
| Nmap `-A` | Requests operating system and version detection, default scripts, and traceroute. The OS fingerprint in this capture was a tentative Windows Server estimate. |
| Gobuster `dir` mode | Compares the web server’s responses to candidate paths. |

The web scan recorded HTTP `301` redirects for two case variants. A redirect points the browser to another URL. The browser capture showed a blog, where a byline gave an account clue and a public comment exposed a likely password. The successful RDP sign-in confirmed that the exposed secret was usable on the Windows host. The desktop copy of `user.txt` recorded the user-level result. [HTTP 301](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/301)

#### Remmina setup

Remmina is a graphical remote desktop client for Linux. On Debian-based systems, install Remmina and its RDP plug-in with the following commands. [Remmina installation guide](https://remmina.org/how-to-install-remmina/)

```bash
sudo apt update
sudo apt install remmina remmina-plugin-rdp
```

| Command or option | What it does |
| --- | --- |
| `remmina -c 'rdp://USER@HOST'` | Opens an RDP connection profile for an authorized account and host. Replace the two placeholders with your connection details. I entered the password when the client prompted me. |
| `remmina --help` | Lists the command-line options available in the installed version. |
| Remmina graphical interface | Lets you select RDP and supply the host and username in a connection profile. |
| FreeRDP or Windows Remote Desktop Connection | FreeRDP offers a command-line client. Windows includes the Remote Desktop Connection client (`mstsc`). |

<details>
<summary>Task 2 overview, network results, website, and desktop evidence</summary>

![TryHackMe Task 2 showing accepted answers with values redacted](images/02-room-enumeration.png)

![Nmap service results for Microsoft IIS and Terminal Services](images/03-discovered-services.png)

![Gobuster output showing HTTP 301 responses with paths and destinations redacted](images/04-directory-redirects.png)

![Blog article with its author name redacted](images/05-published-site.png)

![Public comment with the account name and password redacted](images/06-public-comment.png)

![Windows desktop inside the Remmina client with machine identifiers redacted](images/07-remmina-session.png)

![The user flag file open in Notepad with its value redacted](images/08-user-flag.png)

</details>

### Task 3 · Windows privilege elevation

The browser history contained a search for a Windows vulnerability, and an executable related to the exercise was still on the desktop. The published vulnerability record described a privilege enforcement flaw in the Windows Certificate Dialog. User Account Control (UAC) normally asks for consent or administrator credentials when an application requests elevation. The flaw affected that boundary. [Microsoft UAC documentation](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)

<details>
<summary>Task 3 overview, browser history, executable, and vulnerability record</summary>

![TryHackMe Task 3 acceptance indicators with submitted values redacted](images/09-room-elevation.png)

![Internet Explorer history with the vulnerability identifier redacted](images/10-browser-history.png)

![Leftover Windows executable with the filename redacted](images/11-desktop-executable.png)

![Microsoft's description of the certificate dialog privilege enforcement issue](images/12-vulnerability-record.png)

</details>

Four supplied excerpts from Prerna Kuchhal’s *Blaster* article on Medium show the Windows interfaces involved. The UAC prompt asks for administrator credentials, and the certificate window identifies the executable’s publisher. The location error records a dialog encountered in the reference run.

<details>
<summary>Four Windows interface excerpts from Prerna Kuchhal’s write-up</summary>

![Windows desktop context menu for a selected executable with the highlighted action redacted](images/13-reference-context-menu.png)

![UAC credential prompt with the program details and account identifier redacted](images/14-reference-uac-dialog.png)

![Windows certificate information dialog showing publisher information](images/15-reference-certificate.png)

![Windows Location is not available dialog with the path redacted](images/16-reference-location-error.png)

</details>

The elevated Command Prompt reported a Windows identity with broad local privileges. Reading `root.txt` from the administrator’s desktop corroborated the identity check. [Microsoft `whoami` reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)

| Command Prompt command | Evidence it provides |
| --- | --- |
| `whoami` | Prints the account identity of the current process. |
| `cd` and `dir` | Select a folder and list its files so the evidence file can be located. |
| `type` | Displays the contents of a text file in Command Prompt. |

<details>
<summary>Elevated process identity and administrator flag evidence</summary>

![Elevated Command Prompt running whoami with the account identity redacted](images/17-elevated-identity.png)

![Administrator desktop file listing and root flag output with the flag redacted](images/18-root-flag.png)

</details>

### Task 4 · Remote session and persistence

A reverse session begins when the Windows host connects back to the listening system. The lab console recorded that event after its background job started. The Task 4 capture shows the final persistence checkpoint still pending. Verifying persistence would require evidence of the startup behavior after a reboot.

| Console observation | What it establishes |
| --- | --- |
| `show options` and `show targets` | Display available settings and execution environments. In the capture, the target list includes PSH, short for PowerShell. |
| Background job and server messages | Show that the delivery job was running and ready to handle a request. |
| Meterpreter session-open message | Identifies the point in the console log when remote access was established. |

<details>
<summary>Task 4 room status and redacted framework console evidence</summary>

![Task 4 answer status indicators with the final checkpoint still pending](images/19-room-session-verification.png)

![Metasploit console after a module was loaded with its operational details redacted](images/20-framework-console.png)

![Metasploit options table with network settings redacted](images/21-framework-network-options.png)

![Metasploit execution environments listed with their numeric values redacted](images/22-framework-targets.png)

![Metasploit payload selection output with the selection redacted](images/23-framework-payload-selection.png)

![Framework job startup output recording that a session had yet to open](images/24-framework-job.png)

![Meterpreter session-open message with network endpoints redacted](images/25-framework-session.png)

</details>

## Answer verification

| Task | Result supported by the captures |
| --- | --- |
| 1 | Windows lab machine running. |
| 2 | Room responses accepted. Remmina desktop and `user.txt` access recorded. |
| 3 | Room responses accepted. Elevated identity and `root.txt` access recorded. |
| 4 | Remote session recorded. Final persistence checkpoint pending in the submitted evidence. |

## Lessons learned and remediation

- Remove secrets from published comments and rotate any credential that appeared there. Keep RDP reachable only through a managed access path, and review its sign-in events after a disclosure. [Microsoft Remote Desktop guidance](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access)
- Patch Windows privilege elevation flaws promptly and remove obsolete executables through the organization’s software inventory process. Review unexpected elevated processes alongside the file’s publisher signature and provenance. [Microsoft UAC documentation](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)
- Correlate PowerShell script activity with process creation, outbound connections, and new startup entries. Review those records around sign-in and reboot times. [Microsoft PowerShell logging](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7.5)

## Conclusion

The web disclosure made a Windows desktop reachable with the lab account, and the host’s local privilege flaw expanded what that session could access. Restricting remote desktop access and fixing local elevation flaws address different points in that chain.

## References

- [TryHackMe Blaster room](https://tryhackme.com/room/blaster)
- [Remmina installation guide](https://remmina.org/how-to-install-remmina/)
- [Nmap output reference](https://nmap.org/book/man-output.html)
- [Gobuster project documentation](https://github.com/OJ/gobuster)
- [Microsoft Remote Desktop guidance](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access)
- [Microsoft User Account Control documentation](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)
- [Prerna Kuchhal’s *Blaster* article screenshot excerpts](#task-3--windows-privilege-elevation)
