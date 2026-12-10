# Overpass | TryHackMe Write-up

![TryHackMe room banner introducing Overpass](images/room-banner.png)

## Room introduction

Overpass is a TryHackMe lab about a student-built password manager. The room asks for two flags, one accessible to a standard Linux account and one restricted to root, the system administrator. The evidence follows the web application, the exposed SSH credential, and the build job that crossed the final privilege boundary.

The figures are cropped from the supplied lab screenshots. Opaque redactions cover flags, addresses, credential material, and inputs used to reproduce the bypass and escalation.

## Connect to the lab

The captured session used a Kali terminal and a browser. For a local Kali setup, connect through TryHackMe's VPN, start the room machine, and use the address assigned to that instance. The browser was used for the web service and OpenSSH for the remote Linux shell.

### Tools used

| Tool | Role in the lab |
| --- | --- |
| Nmap | Identified the reachable TCP services and recorded their service fingerprints. |
| Gobuster | Recorded web routes that responded to requests, including a redirect to the administrative area. |
| Browser and developer tools | Displayed the public and restricted pages and showed how the login form handled a session. |
| John the Ripper and its SSH key converter | Assessed the strength of the exposed key's passphrase offline, without sending login attempts to the SSH server. |
| OpenSSH | Recorded a successful encrypted terminal session to the lab machine. |
| Python HTTP server | Logged the build-file requests and their HTTP response codes. |
| Linux shell | Inspected scheduled jobs, file permissions, and the effective account. |

## Service discovery and the web application

Nmap reported two open TCP ports. The HTTP response in the browser identified the application as Overpass. Its homepage advertised a password manager, and an HTML comment questioned the claim that its cryptography was military grade.

| Port | Service | Observation |
| --- | --- | --- |
| 22/tcp | SSH | OpenSSH on Ubuntu. |
| 80/tcp | HTTP | Nmap reported a Go HTTP service. The browser displayed the Overpass homepage. |

![Nmap results listing SSH and HTTP as open](images/nmap-services.png)

Gobuster recorded a `301` redirect for the administrative area. A redirect asks the browser to visit another URL. Following it displayed a login form, which established what the restricted area looked like before the session check.

<details>
<summary>Homepage, source comment, and route discovery</summary>

![Public Overpass homepage introducing the password manager](images/homepage.png)

![HTML comment questioning the password manager's cryptography](images/source-comment.png)

![Gobuster recording HTTP redirects with the administrative route obscured](images/directory-discovery.png)

</details>

![Administrator page requesting a username and password](images/admin-login.png)

### What the login JavaScript trusted

`login()` collected the form fields and sent them to the server as URL-encoded POST data. It read the response as text and recognized failure by matching one literal error message. Every other resolved response went to `Cookies.set()` and triggered navigation to the administrator page. Because `fetch()` resolves even on HTTP error statuses such as `401` or `500`, a different error body could be stored as a session value.

The cookie written by JavaScript was accessible to page scripts. The server should create a session only after verifying credentials and set its cookie with `HttpOnly`, `Secure`, and an appropriate `SameSite` policy. The browser can then redirect after an explicit success response. Unexpected responses should leave the user at the login form.

The captured browser test reached the administrator page without a valid server-issued session. That result concerns the server's handling of the protected request. The response exposed an encrypted RSA private key, so the session failure exposed a credential usable outside the web application.

![Restricted Overpass administrator page displayed in the browser](images/admin-response.png)

<details>
<summary>Login script, browser session check, and key header</summary>

![Excerpt of the login JavaScript with the endpoint and cookie details obscured](images/login-script.png)

![Browser console captured during the session check with the input obscured](images/browser-session-check.png)

![RSA private-key header showing the key was encrypted, with the key data cropped out](images/encrypted-key-header.png)

</details>

### OWASP Top 10 (2025)

| Category | How it applies to Overpass |
| --- | --- |
| A01:2025 Broken Access Control | The application returned restricted content, including an encrypted private key, to a request without a valid administrative session. |
| A04:2025 Cryptographic Failures | The login page was served over HTTP. The credentials and session data sent over that connection lack transport encryption. |
| A07:2025 Authentication Failures | The observed session check failed to establish an authenticated identity before serving the administrator page. A valid session must be issued and checked server-side. |
| A10:2025 Mishandling of Exceptional Conditions | The JavaScript maps every response except one expected error message to its success path. Checking the HTTP status and an explicit authentication result would keep unexpected errors on the failure path. |

## SSH access and the user flag

The offline audit recovered a matching passphrase. That passphrase unlocked the private key locally, and SSH used the key to authenticate to the server. The Ubuntu welcome banner records the successful login. In the home directory, `user.txt` contained the user flag and `todo.txt` referred to an automated build whose output was missing from the website.

| Recorded command | Purpose |
| --- | --- |
| `chmod 600` | With the local key file as its argument, limits access to read and write permissions for the file's owner. |

![SSH passphrase prompt followed by the Ubuntu welcome banner](images/ssh-session.png)

<details>
<summary>Key audit, local permissions, and user evidence</summary>

![SSH key conversion utility in the audit preparation, with the arguments obscured](images/key-audit-preparation.png)

![John the Ripper reporting a successful guess and completed audit, with the passphrase obscured](images/key-audit-result.png)

![Local command restricting the private key file to owner read and write access](images/local-key-permissions.png)

![User flag value obscured above the note mentioning the automated build](images/user-flag-and-notes.png)

</details>

## Scheduled build and root access

The build note led to the system crontab. Its build job ran as root and executed a script fetched over HTTP. The hosts file, which supplies local hostname-to-address mappings, was owned by root but had mode `0666`. That mode allowed any local account to change those mappings. The build job trusted code from a source whose network destination could be changed by an unprivileged account.

| Recorded command | What the output established |
| --- | --- |
| `cat /etc/crontab` | The system-wide schedule included a build job with `root` in the account column. |
| `ls -l /etc/hosts` | The permission string `-rw-rw-rw-` showed that the owner, group, and other users could write to the file. |
| `stat` | The resulting executable was owned by root and had mode `4755`, with the set-user-ID bit set. |
| `id` | The resulting process had effective user ID `0`, which gave it root privileges. |

<details>
<summary>Scheduled job and hosts-file evidence</summary>

![System crontab showing the build job's root account with its schedule and command obscured](images/cron-build-job.png)

![File listing showing that the root-owned hosts file was writable by all users](images/hosts-permissions.png)

![Hosts-file editor with addresses and changed hostnames obscured](images/hosts-editor.png)

</details>

### Delivery and execution evidence

The lab captures show a replacement build file and a local HTTP listener. Two `200` responses in the HTTP log confirm that the server returned the requested file. The later terminal session provides evidence of execution. A root-owned executable appeared with mode `4755`, which allows it to run with the file owner's effective identity. The `euid=0(root)` output confirms that the process had that identity.

<details>
<summary>Build-file preparation, local listener, and HTTP delivery</summary>

![Build-file preparation showing the shell script header with the command and body obscured](images/build-file-preparation.png)

![HTTP server reporting that it was listening, with the address and port obscured](images/http-listener.png)

![Two successful HTTP 200 responses with the request paths and addresses obscured](images/http-delivery.png)

</details>

The standard user session received `Permission denied` when reading the root flag. The elevated session could read it, and TryHackMe marked both flags correct.

![Terminal output showing root ownership, set-user-ID permissions, denied access before escalation, and effective root identity](images/root-verification.png)

![TryHackMe marking both flag submissions correct with the answers obscured](images/room-completion.png)

## Lessons learned

- Validate each administrative request against a server-side session. Credentials or session data supplied by a browser require verification before the server returns restricted content. [OWASP session guidance](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- Keep SSH private keys out of web responses and rotate any key that has been disclosed. The recovered passphrase shows how a weak passphrase can fail to protect an exposed copy.
- Limit writes to system hostname mappings to administrators. Run scheduled builds with a dedicated account and verify build artifacts before executing them. [Linux crontab reference](https://man7.org/linux/man-pages/man5/crontab.5.html)
- Use file metadata and runtime identity to investigate privileged execution. HTTP logs record delivery, and host evidence shows what ran and with which privileges. [GNU Coreutils stat reference](https://www.gnu.org/software/coreutils/manual/html_node/stat-invocation.html)

## Conclusion

TryHackMe verified both privilege levels. In each transition, a more privileged component relied on an input that a less privileged user could influence. Checking sessions at the protected resource and verifying build inputs before privileged execution would have interrupted that chain.

## References

- [Overpass on TryHackMe](https://tryhackme.com/room/overpass)
- [Nmap service and version detection](https://nmap.org/book/man-version-detection.html)
- [OWASP Top 10 (2025)](https://owasp.org/Top10/2025/)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [MDN guide to HTTP status handling with Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch#handling_the_response)
- [Linux crontab manual](https://man7.org/linux/man-pages/man5/crontab.5.html)
- [GNU Coreutils stat manual](https://www.gnu.org/software/coreutils/manual/html_node/stat-invocation.html)
