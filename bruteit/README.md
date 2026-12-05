# TryHackMe Brute It Writeup

## About This Room

Brute It is a TryHackMe room about password guessing, offline cracking, and Linux privilege escalation. My lab session started with a default web page and ended with a root shell. Three separate credentials mattered along the way: the web administrator’s password, the passphrase that protected an SSH private key, and the Linux root account’s password. [TryHackMe room](https://tryhackme.com/room/bruteit)

![TryHackMe’s Brute It room banner](images/room-overview.png)

## Reconnaissance

### Identify the exposed services

I started with an Nmap scan of the room machine. The command below uses the same options as my terminal capture. `<lab-host>` stands for the IP TryHackMe assigned to the machine for the session.

```text
nmap -sS -sV -Pn -A <lab-host>
```

| Option | What it does |
| --- | --- |
| `-sS` | Runs a TCP SYN scan. A SYN/ACK response indicates an open port, and a reset indicates a closed port. |
| `-sV` | Probes open ports to identify the services listening on them and their versions. |
| `-Pn` | Skips host discovery and treats the specified host as up for scanning. |
| `-A` | Enables OS detection, service version detection, default scripts, and traceroute. It already includes version detection, so `-sV` was redundant in this run. |

The scan showed SSH on `22/tcp` and HTTP on `80/tcp`. Nmap identified Apache and reported the title of its default Ubuntu page. That made the web service my next stop. SSH became relevant once the web application exposed a private key.

![Nmap service rows showing SSH and HTTP](images/exposed-services.png)

### Gobuster and HTTP directory discovery

I used `gobuster` in `dir` mode to check for web content beyond the default page. The terminal reported HTTP `GET` as the request method and 4,613 out of 4,613 candidates processed. The status codes show how the server handled the requests that appear in the results.

| Status | What it showed in this run |
| --- | --- |
| `301 Moved Permanently` | The server redirected the request to the slash-terminated version of the path. Following that redirect led to the login page. |
| `200 OK` | The server returned the default index page. |
| `403 Forbidden` | The server refused access to the requested resource. |

![Gobuster directory enumeration banner and the redirect, success, and forbidden results](images/http-responses.png)

### Inspect the login page source

I opened the login page’s HTML using the browser’s **View Page Source** feature. A developer comment disclosed the administrator username. The browser received that comment even though it never appeared in the rendered page. Publishing account details in HTML gives a password guesser a known username to focus on.

![HTML comment that disclosed the administrator username, with identifying details masked](images/html-comment.png)

## Gaining Access

### Hydra and the web login

I used `hydra` to test password guesses against the web login. The run held the account name fixed while the application evaluated each password guess. Hydra reported one valid password for the single target. Strong, unique administrator passwords, multi-factor authentication, and login throttling address this stage. [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

![Hydra version banner and summary reporting one valid web login](images/web-login-result.png)

The authenticated page contained the web flag and linked to an RSA private key. A private key is itself a credential, so the web login exposed a separate way to authenticate to the Linux host. Keeping private keys out of web-served content addresses that exposure.

![Link label for the RSA private key on the authenticated page](images/exposed-key-link.png)

### John the Ripper and the SSH key passphrase

The private key was encrypted with a passphrase. My first run of `john`, the John the Ripper executable, classified the input as CryptoSafe data. Its summary showed zero recoveries and 25 entries remaining under that format.

![First offline attempt reporting zero recovered passwords](images/first-offline-result.png)

`ssh2john` is the format adapter for encrypted SSH private-key data. The later John the Ripper run loaded one SSH key entry, labeled it a “password hash,” and reported `1g`, meaning one successful guess. The following SSH session confirmed that the recovered passphrase unlocked the key.

![John the Ripper identifying one SSH private-key entry and reporting one recovery](images/ssh-key-result.png)

### Read the SSH session output

I used `chmod` to restrict access to the local key file and OpenSSH to start the session. The key file in my terminal was named `rsa.txt`. The same command format applies when connecting with an authorized key.

```text
chmod 600 rsa.txt
ssh -i rsa.txt <user>@<lab-host>
```

| Part | What it does |
| --- | --- |
| `chmod 600 rsa.txt` | The `6` gives the owner read (`4`) and write (`2`) access. The two zeros remove group and other users’ permissions. |
| `ssh -i rsa.txt` | Tells the SSH client which identity file to use for authentication. |
| `<user>@<lab-host>` | Selects the remote account and the machine to connect to. |

The SSH client prompted for the key passphrase, then displayed the Ubuntu welcome banner. The passphrase unlocked the local key, and SSH used that key to authenticate to the server. From the resulting unprivileged shell, I used `ls` to find the user flag file and `cat` to read it.

![SSH key-passphrase prompt followed by the Ubuntu welcome banner](images/ssh-session.png)

## Privilege Escalation

### Exposure of the root password hash

The unprivileged account had an overly broad `sudo` permission that exposed protected local password records. The root record contained a salted SHA-512-crypt hash. A salt makes accounts with the same password produce different hashes when their salts differ. Read access alone exposed data that could be tested away from the host’s login controls.

### John the Ripper and the root password hash

John the Ripper identified this input as `sha512crypt`. It found a saved match in its local results and reported `1 password hash cracked, 0 left`. The result came from checking a Linux account’s password hash offline. The earlier John run checked a passphrase that protected an SSH private key.

![Summary reporting a recovered password for the root hash](images/root-password-result.png)

### Verify the root session

I used `su` to switch accounts. It prompted for the target account’s password. After the switch, I checked the working directory and effective user, then inspected the directory contents.

```text
pwd
whoami
ls
ls -la
```

`pwd` still showed the unprivileged user’s home directory. `whoami` returned `root`, which confirmed the account switch. `ls` listed the visible files. In `ls -la`, `-l` added details such as ownership and permissions, and `-a` included hidden entries. I then changed directories and confirmed access to the root flag.

| Command format | Where I used it |
| --- | --- |
| `cd <directory>` | Moved to the directory containing the root flag. |
| `cat <file>` | Displayed each flag file after access was established. |

![The whoami command returning root](images/root-identity.png)

## Conclusion and Lessons Learned

- **Expect administrative pages to be discoverable.** Review the HTML delivered to users for account hints, and require strong authentication on administrative routes.
- **Treat an exposed private key as compromised.** Replace it and revoke the old key’s access. A strong key passphrase reduces the immediate risk from a copied key, while key rotation cuts off future use. [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Keep privileged read access narrow.** Review what delegated commands can read. Exposure of password hashes creates an offline guessing opportunity that server-side rate limits cannot control.
