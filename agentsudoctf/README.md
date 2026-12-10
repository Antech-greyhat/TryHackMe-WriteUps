# Agent Sudo | TryHackMe Write-up

![Agent Sudo room banner with the premise of investigating an underwater server](images/room-banner.png)

**By Antech** · **Linux and network security**

## Room introduction

Agent Sudo is a capture-the-flag lab about a fictional underwater server. The goal is to trace clues across the server’s services and recover two flags, the tokens TryHackMe uses to confirm user and administrator access. The screenshots show the findings with IP addresses, credentials, flags, and room answers obscured. [TryHackMe room](https://tryhackme.com/room/agentsudoctf)

## Task 1. Connect to the lab

I started the lab machine and used TryHackMe’s OpenVPN configuration to connect from my own machine. OpenVPN provided a route to the lab network. The AttackBox is TryHackMe’s browser-based alternative and was off during this session.

![Task 1 showing the lab machine on, the AttackBox off, and deployment marked correct](images/lab-setup.png)

### Tools used

| Tool | Role in the lab |
| --- | --- |
| Nmap, browser, and curl | Identify listening services, read the web announcement, and compare HTTP responses. |
| Hydra and an FTP client | Check password strength against the lab’s FTP service and retrieve its files. |
| Binwalk, Zip2John, John the Ripper, and 7-Zip | Detect the embedded archive, audit its password against a local copy, and open it with the password. |
| CyberChef and Steghide | Decode a Base64 clue and recover a passphrase-protected message from a JPEG. |
| OpenSSH, Base64, and ExifTool | Open an encrypted terminal session, copy an image as text, and verify the reconstructed file’s format. |
| Google Lens, sudo, and whoami | Look for visual matches to the photo, inspect delegated privileges, and confirm the effective account. |

## Task 2. Identify the services and read the web clue

Nmap showed that FTP was available for file transfer and that the HTTP service was serving an announcement page. In the scan, `open` means a service accepted connections on that port. I followed the page title from the scan to the announcement in the browser. Administrators can use `ss -ltn` on their own server to list the TCP ports listening locally. [Nmap reference guide](https://nmap.org/book/man.html)

![Selected Nmap results showing FTP, HTTP, and the announcement page title](images/nmap-services.png)

The announcement asked agents to include their codename in the request. I used curl to compare the response text. One response addressed an account by name and warned that its password was weak. That account was the lead for the FTP check.

![The public web announcement asking agents to use their codename](images/web-clue.png)

![The separate HTTP response warning an agent about a weak password, with the name obscured](images/http-response.png)

![TryHackMe marking the service discovery, redirect, and agent questions correct](images/enumeration-verified.png)

## Task 3. Investigate the FTP files

### Confirm the FTP finding

Hydra reported a valid password match in the lab. The FTP server then returned `230 Login successful`, confirming that the service accepted the credential. The directory held a note, a JPEG, and a PNG. My first attempt to transfer the PNG used a `.jpg` extension and returned `550 Failed to open file`. The transfer succeeded when the filename matched the directory listing.

![Hydra’s summary confirming one valid match](images/ftp-audit-result.png)

![FTP response showing the password prompt and successful login result](images/ftp-session.png)

![FTP directory listing, failed transfer message, and successful transfer confirmation](images/ftp-files.png)

### Identify and inspect the embedded ZIP

The FTP note called the downloaded photos decoys. Binwalk matched the PNG signature at the start of one file and an encrypted ZIP signature farther into it. The extraction output warned that an external `jar` program was missing. The next directory listing still showed the recovered ZIP.

| Local command | What it tells you |
| --- | --- |
| `cat To_agentJ.txt` | Prints the downloaded note. |
| `file cutie.png` | Identifies the outer image format from the file contents. |
| `binwalk cutie.png` | Looks for recognizable file signatures at offsets inside the image. |
| `unzip -l archive.zip` | Lists an archive’s members. Substitute the name of your local archive. |

![The downloaded note describing the photos as decoys](images/ftp-note.png)

![Binwalk identifying an encrypted ZIP signature inside the PNG](images/archive-signature.png)

![Binwalk reporting the archive and an external extractor warning](images/archive-extraction.png)

Zip2John prepared the local archive data for John the Ripper, which tested password candidates offline. With a valid password, 7-Zip opened the ZIP and reported `Everything is Ok`. The extracted note contained a short encoded string.

![The recovered ZIP in the extraction folder and John the Ripper’s completed session](images/archive-audit.png)

![7-Zip showing the password prompt and confirming successful extraction](images/archive-open.png)

![The extracted note with its encoded string obscured](images/archive-note.png)

### Recover the message from the JPEG

CyberChef’s **From Base64** operation made the string readable. Its output served as the passphrase for Steghide. Steghide recovered a text file from the separate JPEG, and the message identified a second account and its SSH password. [CyberChef](https://gchq.github.io/CyberChef/)

![CyberChef’s From Base64 recipe with the input and output obscured](images/base64-note.png)

![The recovered JPEG message with account names and the credential obscured](images/jpeg-message.png)

![TryHackMe marking the five password and account questions correct](images/file-analysis-verified.png)

## Task 4. Verify the user flag and research the photo

The first SSH authentication attempt returned `Permission denied`. The next attempt reached the Ubuntu welcome screen and a regular user shell. In the home directory, the flag file and the photo were separate pieces of evidence.

![SSH output showing an authentication retry, the Ubuntu welcome, and the user shell](images/ssh-session.png)

![The user flag file read in the shell with its value obscured](images/user-flag-read.png)

### Reconstruct the image locally

I encoded the photo in the SSH terminal so I could copy its bytes as printable text. I saved that text on my machine in a file named `copy` and decoded it into `image.jpg`. The example uses `photo.jpg` for the filename on the server. [GNU Coreutils Base64 documentation](https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html)

| Command | Where and why I used it |
| --- | --- |
| `base64 photo.jpg` | In the SSH shell, convert the image bytes to printable text for copying. |
| `base64 -d copy > image.jpg` | On my machine, decode the pasted text. The `>` sends the bytes to the image file. |
| `exiftool image.jpg` | On my machine, inspect file type, MIME type, dimensions, and metadata. |
| `file --mime-type image.jpg` | A shorter local check for the reconstructed file’s type. |

![The remote shell displaying the start of the Base64 output](images/image-encode.png)

![The local terminal saving the copied text and decoding it into image.jpg](images/image-decode.png)

![ExifTool reporting a JPEG image with dimensions of 1,000 by 300 pixels](images/image-metadata.png)

### Identify the incident in the photo

ExifTool confirmed the reconstructed file was a 1,000 × 300 JPEG. I submitted it to Google Lens, which showed source leads from the National Space Centre and The Telegraph. The reverse image search suggested an incident name, and TryHackMe accepted it. [Google Lens image search help](https://support.google.com/websearch/answer/1325808)

![Google Lens reverse image search results with identifying terms obscured](images/image-search.png)

![TryHackMe marking the user flag and photo incident questions correct](images/user-task-verified.png)

## Task 5. Inspect sudo policy and verify root access

`sudo` lets an administrator control which commands users can run as other accounts. The permission list showed a broad rule with an explicit exception for root. The installed version fell within the advisory’s affected range. The subsequent `whoami` output confirmed that the lab session reached root, and the root note held the final flag and Agent R’s identity. [sudo manual](https://www.sudo.ws/docs/man/sudo.man/)

| Command | What it verifies |
| --- | --- |
| `sudo -l` | Lists the commands and target accounts allowed by the current sudo policy. |
| `sudo -V` | Reports sudo version information. On Ubuntu, `dpkg-query -W sudo` reports the installed package version. |
| `whoami` | Prints the effective account name. An alternative is `id -u`, which prints the effective numeric user ID. |

![The sudo permission listing and installed version with the account and rule details obscured](images/sudo-review.png)

![Excerpt of the published CVE record describing affected sudo releases](images/sudo-advisory.png)

![The lab shell’s whoami output confirming root](images/root-identity.png)

![The root note read in the lab with the flag and signatory obscured](images/root-flag-read.png)

![TryHackMe marking the CVE, root flag, and bonus questions correct](images/root-task-verified.png)

## Lessons learned

- **Authenticate restricted pages on the server.** Clients control the metadata they send with HTTP requests. Restricted content should depend on a verified session or credential.
- **Keep passwords out of shared files.** A common password can expose an FTP share, and hiding another password in a photo still leaves it in the share. Store credentials through a dedicated secrets manager.
- **Check file signatures and source context.** A valid PNG can also contain an embedded archive. File metadata establishes properties such as format and size, and matching the image to a source helps establish its subject.
- **Patch sudo and narrow its rules.** Check the distribution’s package advisories and limit delegated access to the accounts and commands needed for the job.

## Conclusion

The lab’s web, FTP, and SSH services exposed clues that were more consequential together. A weak FTP credential exposed files containing another login, and that user session reached a vulnerable sudo configuration. The TryHackMe task screens confirm the user and root findings.

## References

- Lab and connection options. [Agent Sudo](https://tryhackme.com/room/agentsudoctf)
- Service discovery and file inspection. [Nmap reference guide](https://nmap.org/book/man.html) · [ExifTool documentation](https://exiftool.org/exiftool_pod.html)
- Encoding and image research. [GNU Coreutils Base64](https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html) · [CyberChef](https://gchq.github.io/CyberChef/) · [Google Lens image search help](https://support.google.com/websearch/answer/1325808)
- Privilege policy and vulnerability records. [sudo manual](https://www.sudo.ws/docs/man/sudo.man/) · [CVE Program](https://www.cve.org/)
