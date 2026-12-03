# TryHackMe Brute It Writeup

## About This Room

Brute It is a TryHackMe room about password guessing, offline cracking, and Linux privilege escalation. My lab session started with a default web page and ended with a root shell. Three separate credentials mattered along the way: the web administrator’s password, the passphrase that protected an SSH private key, and the Linux root account’s password. [TryHackMe room](https://tryhackme.com/room/bruteit)

![TryHackMe’s Brute It room banner](images/room-overview.png)

## Reconnaissance

### Identify the exposed services

I used Nmap to see which services the machine exposed. The results showed SSH on `22/tcp` and HTTP on `80/tcp`. The HTTP response identified Apache and showed its default Ubuntu page. That made the web application the next place to investigate, while SSH became relevant later when the application exposed a private key.

![Nmap service rows showing SSH and HTTP](images/exposed-services.png)

### Inspect the web application

Web content discovery showed that the default page was only one of several HTTP responses. A `301` led to a login page, a `200` marked content the server returned directly, and several `403` responses showed where the server refused access. The redirect was the result that moved the investigation forward.

![Directory discovery results showing redirect, success, and forbidden responses](images/http-responses.png)

The login page’s HTML included a developer comment that disclosed the administrator username. The browser received that comment even though it never appeared in the rendered page. Publishing account details in HTML gives a password guesser a known username to focus on.

![HTML comment that disclosed the administrator username, with identifying details masked](images/html-comment.png)

## Gaining Access

### Web login and the exposed private key

The web login accepted a guessable administrator password. The authenticated page contained the web flag and linked to an RSA private key. That turned access to one web account into exposure of a separate credential used by the Linux host. Strong, unique administrator passwords, multi-factor authentication, and login throttling address the web login failure. Keeping private keys outside web-served content addresses the second failure independently. [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

![Terminal summary reporting one valid web login](images/web-login-result.png)

![Link label for the RSA private key on the authenticated page](images/exposed-key-link.png)

### Key passphrase and SSH session

The private key was encrypted with a passphrase. My first offline attempt interpreted the input as a different format and recovered nothing. A later attempt recognized it as an SSH private key and recovered the passphrase. Once a copy of a private key is exposed, guesses against its passphrase happen locally, outside the server’s login controls.

![First offline attempt reporting zero recovered passwords](images/first-offline-result.png)

The SSH client prompted for the key passphrase, then displayed the Ubuntu welcome banner. The passphrase unlocked the local key, and SSH used that key to authenticate to the server. From the resulting unprivileged shell, I verified access to the user flag.

![SSH key-passphrase prompt followed by the Ubuntu welcome banner](images/ssh-session.png)

## Privilege Escalation

### Exposure of the root password hash

The unprivileged account had an overly broad `sudo` permission that exposed protected local password records. The root record contained a salted SHA-512-crypt hash. With a copy of that record, password guesses could be checked offline, and one matched the hash. This showed how privileged read access can lead to full account compromise even when the delegated task itself only reads files.

![Summary reporting a recovered password for the root hash](images/root-password-result.png)

### Verify the root session

After switching accounts, `whoami` returned `root`, confirming the effective user. The earlier `pwd` output still showed the unprivileged user’s home directory. The working directory and the account running the shell are separate pieces of state. I then confirmed access to the root flag.

![The whoami command returning root](images/root-identity.png)

## Conclusion and Lessons Learned

- **Expect administrative pages to be discoverable.** Review the HTML delivered to users for account hints, and require strong authentication on administrative routes.
- **Treat an exposed private key as compromised.** Replace it and revoke the old key’s access. A strong key passphrase reduces the immediate risk from a copied key, while key rotation cuts off future use. [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Keep privileged read access narrow.** Review what delegated commands can read. Exposure of password hashes creates an offline guessing opportunity that server-side rate limits cannot control.
