# Ice

[TryHackMe room](https://tryhackme.com/room/ice)

![Ice room overview on TryHackMe](./screenshots/room-intro.png)

## Introduction

Ice is a TryHackMe room about a legacy Windows workstation running the Icecast streaming server. The lab follows the evidence from a reachable network service through a Windows session, a change in privileges, and exposure of credential material. The captures below show the service inventory, framework output, and Windows security state. Addresses, credential values, and operational details are masked or cropped in the published images.

[Connect](#task-1--connect) · [Recon](#task-2--recon) · [Gain Access](#task-3--gain-access) · [Escalate](#task-4--escalate) · [Looting](#task-5--looting) · [Post-Exploitation](#task-6--post-exploitation) · [Extra Credit](#task-7--extra-credit)

| Tool | Role in the room |
| --- | --- |
| OpenVPN and `ip` | Connect a local Linux system and verify the lab-facing address and route. |
| Nmap | Identify reachable TCP ports and gather service fingerprints. |
| CVE Details | Identify the Icecast CVE and separate its CVSS base and impact scores. |
| Metasploit Framework | Organize modules and record sessions. Meterpreter provides the interactive session seen in the captures. |
| Kiwi and Mimikatz | Illustrate the credential and Kerberos exposure associated with a privileged Windows session. |

## Task 1 — Connect

Start the room machine and wait for its address to appear. It can take a few minutes to boot, and the room says it does not reply to ICMP echo requests. The TryHackMe AttackBox already has lab connectivity. For a local Linux machine, download your OpenVPN profile from the access page and connect with it. [TryHackMe access page](https://tryhackme.com/access)

```bash
sudo openvpn --config ~/Downloads/your-profile.ovpn
```

Use your downloaded filename and keep OpenVPN running. Wait for `Initialization Sequence Completed`, then run the following in a second terminal. Replace `LAB_TARGET_IP` with the machine address from the room.

```bash
ip -br -4 addr show dev tun0
ip -4 route get LAB_TARGET_IP
```

`ip -br -4 addr show dev tun0` shows the tunnel's IPv4 address in a compact format. Use the address before the `/` prefix length. The room calls this lab-facing local address `LHOST`. The room's machine tile shows the separate target address. If the tunnel has a different name, `ip -br addr` lists the interfaces and the route lookup shows the outgoing interface and selected `src` address.

<details>
<summary>Connection prompt and Linux interface listing</summary>

![TryHackMe Connect prompt and the note about ICMP](./screenshots/task-01-connect-view.png)

![Linux interface listing with network addresses masked](./screenshots/task-01-vpn-interfaces.png)

</details>

## Task 2 — Recon

The room asks for a TCP inventory, the port used by Microsoft Remote Desktop, the service on TCP 8000, and the Windows hostname. Use the room's machine address for the commands below. The first pass covers Nmap's default TCP port set. The full-port pass matches the scope requested by the room.

```bash
sudo nmap -sS -sV -Pn LAB_TARGET_IP
sudo nmap -sS -sV -Pn -p- LAB_TARGET_IP
```

| Option | What it does |
| --- | --- |
| `-sS` | Uses TCP SYN probes to classify ports. On Linux, sending these raw packets typically requires elevated privileges. |
| `-sV` | Probes open ports to identify the application and any version information it exposes. |
| `-Pn` | Skips host discovery and attempts the scan even when the host does not answer a discovery probe. |
| `-p-` | Includes TCP ports 1 through 65535. |

| Evidence | How to read it |
| --- | --- |
| `3389/tcp` was open | One capture labels it `tcpwrapped`, meaning the connection closed before version detection could identify the service. The later scan identifies Microsoft Terminal Services, which provides RDP. |
| `8000/tcp` returned an HTTP service | `http` describes the protocol. The product fingerprint identifies Icecast, the streaming media server. |
| The `Service Info` line included a `Host` field | Nmap reported a Windows hostname separately from the address and port results. Use the hostname field when comparing against an asset inventory. |

The first capture also includes output from the Nmap Scripting Engine's `vuln` category, which checks for potential vulnerabilities. A timeout, access-denied result, or script error leaves that individual check inconclusive. The saved scans show ten open ports and 990 closed ports in the default TCP set.

<details>
<summary>Recon prompt, Nmap output, and service fingerprints</summary>

![Recon task and deployment prompt](./screenshots/task-02-recon-view.png)

![Initial Nmap service scan with the machine address masked](./screenshots/task-02-initial-scan.png)

![Nmap port inventory including Microsoft Terminal Services on TCP 3389](./screenshots/task-02-port-inventory.png)

![Icecast service fingerprint on TCP 8000](./screenshots/task-02-icecast-service.png)

![Nmap Windows service information with the hostname masked](./screenshots/task-02-host-identification.png)

</details>

## Task 3 — Gain Access

The Icecast fingerprint led to **CVE-2004-1561**, a buffer overflow in Icecast 2.0.1 and earlier that can allow remote code execution under the service account. The capture identifies the product. Confirm the installed version from an inventory or the binary before applying the affected-version range to another system. [CVE Details](https://www.cvedetails.com/cve/CVE-2004-1561/) · [NVD](https://nvd.nist.gov/vuln/detail/CVE-2004-1561)

| CVSS v2 field | Value | Meaning |
| --- | --- | --- |
| Base score | 7.5 | Overall severity from exploitability and impact metrics. |
| Impact score | 6.4 | The component that represents effects on confidentiality, integrity, and availability. |

The room uses the Metasploit console to compare module metadata and inspect option tables. The search output lists fields such as disclosure date, rank, and check support. A module match describes what the framework has available. The session-open messages in the next task record an interaction with the lab host.

<details>
<summary>CVE records and redacted Metasploit metadata</summary>

![Gain Access task header](./screenshots/task-03-gain-access-view.png)

![CVE Details CVSS table with the impact score](./screenshots/task-03-cvss-breakdown.png)

![Vulnerability record heading for CVE-2004-1561](./screenshots/task-03-cve-record.png)

![Metasploit matching-module table with the module identifier masked](./screenshots/task-03-module-search.png)

![Metasploit module selection output with operational values masked](./screenshots/task-03-module-selection.png)

![Module and payload option table headings](./screenshots/task-03-option-table.png)

</details>

## Task 4 — Escalate

The console records an initial Meterpreter session. The task asks what account the application ran under, which Windows build it reported, and what architecture the session used. Those fields describe different parts of the investigation.

| Field | Observation | Why it matters |
| --- | --- | --- |
| Initial identity | Icecast ran under a local user account. | An application inherits its account's access to the host and its files. |
| Windows build | Windows 7 build 7601, Service Pack 1. | Use the full build and update inventory to establish patch status. |
| Architecture | The Windows host reported x64 and the original Meterpreter session reported x86. | A 64-bit Windows host can run a 32-bit process. Distinguish host architecture from the bitness of the observed process or session. |
| Privilege | A later token listing includes `SeTakeOwnershipPrivilege`. | This Windows privilege permits taking ownership of securable objects, including files. |

The local assessment output lists possible escalation findings. The line saying the target appears vulnerable is a candidate result. The later session events and privilege list record a change in access. In Windows logs, correlate the service account, logon identifier, and special-privilege events to understand which token gained those rights. [Microsoft event 4672 reference](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4672)

<details>
<summary>Initial process identity, Windows build, and session architecture</summary>

![Escalate task header](./screenshots/task-04-escalate-view.png)

![Meterpreter records the initial session opening](./screenshots/task-04-initial-session.png)

![The server username field with the account value masked](./screenshots/task-04-service-account.png)

![System information with the Windows build and both architecture fields](./screenshots/task-04-system-information.png)

![Windows OS and host architecture excerpt](./screenshots/task-04-host-architecture.png)

</details>

<details>
<summary>Local assessment, session events, and Windows privilege evidence</summary>

![Local assessment output identifies an x86 Windows session](./screenshots/task-04-local-assessment.png)

![Candidate assessment says the target appears vulnerable](./screenshots/task-04-assessment-result.png)

![Framework console status with operational details cropped](./screenshots/task-04-console-status.png)

![Session-related option headings with configuration values cropped](./screenshots/task-04-session-options.png)

![Local address field with its value masked](./screenshots/task-04-local-address.png)

![Framework reports multiple session-open events](./screenshots/task-04-session-events.png)

![Additional session-open event with endpoints cropped](./screenshots/task-04-additional-session.png)

![Windows token privilege list including SeTakeOwnershipPrivilege](./screenshots/task-04-token-privileges.png)

</details>

## Task 5 — Looting

The process inventory shows which workloads are 64-bit and which run under privileged identities. `lsass.exe`, the Local Security Authority Subsystem Service, handles Windows authentication and is a sensitive process to monitor. Process migration moves a session into another running process. The screenshots record a process-context change and a later session identity of `NT AUTHORITY\SYSTEM`.

The Kiwi extension exposes Mimikatz capabilities within Meterpreter. The credential result categories show that the session reached several Windows authentication providers. The room attributes the availability of the lab user's credential material to a scheduled Icecast task running under that account. Check a service or scheduled task's configured identity alongside interactive logons when investigating similar exposure.

On a supported Windows host, enable LSASS protection and Credential Guard where applicable. Audit unexpected process access to LSASS, including Sysmon Event ID 10 where configured. For suspected exposure, establish where the affected credentials were used and rotate them. [Microsoft Sysmon reference](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)

<details>
<summary>Process roles, SYSTEM identity, and redacted credential output</summary>

![Looting task overview](./screenshots/task-05-looting-view.png)

![Windows process inventory with process names and architecture](./screenshots/task-05-process-inventory.png)

![Process architecture and built-in Windows service identities](./screenshots/task-05-service-context.png)

![Console confirms a process-context change](./screenshots/task-05-process-context-change.png)

![Server username output shows NT AUTHORITY SYSTEM](./screenshots/task-05-system-identity.png)

![Kiwi extension load status](./screenshots/task-05-kiwi-extension.png)

![Kiwi capability description with the command name cropped](./screenshots/task-05-kiwi-help.png)

![Credential output section and column headings with all data rows removed](./screenshots/task-05-credential-output.png)

</details>

## Task 6 — Post-Exploitation

The prompts use the Meterpreter help menu to explore what access could expose after a compromise. Treat each menu item as a capability. The Remote Desktop output is a separate record of what the console reported on this host.

| Prompt topic | What to check as a defender |
| --- | --- |
| Local password hashes | Windows stores local account hash material in the Security Accounts Manager. Review exposure and rotate affected local credentials. |
| Remote desktop viewing and microphone capture | A compromised interactive session can expose screen contents and audio. Review endpoint telemetry for unexpected desktop or device access. |
| File timestamp alterations | MACE refers to modification, access, creation, and metadata entry-change times. Compare them with event logs, backup records, and other independently collected timelines. |
| Kerberos golden tickets | A forged ticket-granting ticket is an Active Directory risk tied to exposure of the domain's `krbtgt` key. Assess this scenario in the context of domain evidence. |
| Remote Desktop service and firewall | The console reports that RDP was already enabled and records attempts to set Terminal Services to automatic startup and open the firewall if needed. Verify the effective service and firewall settings and correlate RDP logons with Windows Security event 4624, logon type 10. |

<details>
<summary>Capability descriptions and RDP state output</summary>

![Post-Exploitation task overview](./screenshots/task-06-post-exploitation-view.png)

![Meterpreter help menu headings](./screenshots/task-06-core-help.png)

![Password database help section headings](./screenshots/task-06-credential-audit-menu.png)

![Desktop viewing capability description](./screenshots/task-06-interface-capabilities.png)

![Audio capture capability description](./screenshots/task-06-audio-capabilities.png)

![File timestamp capability description](./screenshots/task-06-timestamp-capabilities.png)

![Kiwi Kerberos capability description](./screenshots/task-06-kerberos-capabilities.png)

![Remote Desktop was already enabled and the console reports changing service startup](./screenshots/task-06-remote-desktop-state.png)

</details>

## Task 7 — Extra Credit

The final prompt is optional and points to Exploit Database as a historical reference for the Icecast vulnerability. For a defensive review, use the CVE record to establish the affected versions, compare it with the installed build, and document who owns the update or replacement. Validate that any retained streaming or management ports are reachable only from the networks that require them.

![TryHackMe Extra Credit task header](./screenshots/task-07-extra-credit-view.png)

## Lessons Learned

- A network fingerprint can establish that a service is reachable and suggest what it is running. Package or binary evidence establishes the version needed for a patch decision.
- A Windows build, process architecture, account, and token privilege list each answer a different question. Record them independently when reconstructing how access changed.
- Scheduled workloads can extend the scope of credential exposure to accounts with no interactive session. Review where those identities run and what credentials need rotation.
- Confirm a service's listener, startup configuration, firewall rules, and logons independently. Each leaves a different record.

## Conclusion

The Ice captures show how exposure from a legacy media service can extend to the host's process privileges and credentials. A remediation review can use the same categories of evidence to confirm a supported Icecast build, test network segmentation, and check that the service runs under a restricted identity.

## References

- Room instructions and lab questions. [TryHackMe Ice](https://tryhackme.com/room/ice)
- Affected Icecast versions and vulnerability scoring. [CVE Details](https://www.cvedetails.com/cve/CVE-2004-1561/) · [NVD](https://nvd.nist.gov/vuln/detail/CVE-2004-1561)
- Nmap scan syntax and output. [Nmap Reference Guide](https://nmap.org/book/man.html)
- Metasploit Framework terminology and console documentation. [Metasploit documentation](https://docs.metasploit.com/)
- Windows privileges and Remote Desktop logon evidence. [Privilege constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/privilege-constants) · [Microsoft event 4624 reference](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624)
