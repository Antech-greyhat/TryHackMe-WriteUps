# Behind Every Door

In this TryHackMe lab, a news site serves a configuration file that contains credentials for its administrative interface. The lab explores how unlinked pages and files can remain publicly reachable and what that exposure means for staff accounts. [TryHackMe room](https://tryhackme.com/room/directorybruteforcing-aoc2026-x8fj2k4rqp)

![Behind Every Door room header on TryHackMe](images/room-overview.png)

## Tools

| Tool | Use in the lab |
| --- | --- |
| TryHackMe AttackBox or OpenVPN | Provides access to the private lab network. The AttackBox runs in the browser. OpenVPN lets you connect from your own computer. |
| `ping` | Checks whether the lab host responds to an ICMP echo request. A reply is evidence of network reachability. |
| Web browser | Displays the application's responses, sign-in form, and authenticated interface. |
| Gobuster | Compares how the web server responds to requests for candidate paths. |

## Walkthrough

### Task 1 · Connect to the lab

Start the assigned lab machine from the room. Use the AttackBox or connect through the TryHackMe VPN. The terminal capture shows echo replies from the assigned host. Loading the site in a browser checks that the web application itself is reachable. [TryHackMe Help Center](https://help.tryhackme.com/en/)

<details>
<summary>Lab setup and connectivity evidence</summary>

![TryHackMe's Task 1 lab setup instructions](images/lab-setup.png)

![Terminal capture showing echo replies with host details masked](images/connectivity-check.png)

</details>

### Task 2 · Unlinked content

The lab news site displays links to its public sections. Directory brute-forcing compares server responses for possible paths, including pages left out of that menu. The capture shows successful requests, redirects, and refusals. An HTTP `200` indicates success, `301` indicates a redirect, and `403` means the server refused the request.

For defenders reviewing a release, a successful response from a private route is a reason to inspect what the server returned and who was authorized to see it.

<details>
<summary>Public site and directory discovery evidence</summary>

![Lab news site with its public navigation](images/task-2-overview.png)

![Directory discovery capture showing only the HTTP response codes](images/content-discovery.png)

</details>

### Task 3 · Exposed configuration and administrative access

The server returned a deployment configuration file directly to the browser. The capture shows fields for the content management system's username and password. Those fields hold settings the application reads when it runs.

The staff dashboard documents the resulting signed-in session. It shows unpublished drafts and controls for staff and settings, illustrating what a leaked staff account can expose.

<details>
<summary>Configuration response, staff sign-in, and dashboard evidence</summary>

![TryHackMe illustration comparing linked and unlinked pages](images/task-3-overview.png)

![Configuration discovery capture showing only the HTTP response codes](images/configuration-exposure.png)

![Browser response showing configuration field names with the values masked](images/configuration-response.png)

![Administrative sign-in form with the address and login details masked](images/admin-sign-in.png)

![Staff dashboard showing the drafts area with its counts masked](images/admin-dashboard.png)

</details>

## Lessons learned

- Test access from a logged-out session. Verify that requests for private files and administrative functions are denied by the server.
- Review which files a release places in the web server's public directory. Keep secret-bearing configuration out of the served tree.
- Treat a publicly served secret as exposed. Remove the file from public access, revoke or rotate the secret, and review relevant access and sign-in logs.

## Conclusion

The room shows how a deployment mistake can undermine a login boundary. Restrict what the web server can publish and limit the privileges of application credentials so a single exposed file has less impact.

## Resources

- Official lab and task material. [TryHackMe · Behind Every Door](https://tryhackme.com/room/directorybruteforcing-aoc2026-x8fj2k4rqp)
- Deployment and server configuration guidance. [OWASP Top 10 · Security Misconfiguration](https://top10.owasp.org/2025/A02_2025-Security_Misconfiguration/)
- Guidance on storing, scoping, and rotating secrets. [OWASP · Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- The weakness category for files served to unintended readers. [MITRE · CWE-552](https://cwe.mitre.org/data/definitions/552.html)
