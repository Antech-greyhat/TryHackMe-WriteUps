# Dreaming | TryHackMe Write-up

**By Antech** · Web application and Linux security

Dreaming asks for three flags, one each for Lucien, Death, and Morpheus. My first visit to the machine showed the standard Apache page. The first clue that led me further was a redirect to `/app/`. Later, the most useful clues were the names attached to files, database entries, and running processes. [TryHackMe room](https://tryhackme.com/room/dreaming)

[Reconnaissance](#1-reconnaissance) · [Web enumeration](#2-web-enumeration) · [Pluck and the web account](#3-pluck-and-the-web-account) · [Lucien](#4-lucien) · [Death](#5-death) · [Morpheus](#6-morpheus) · [Bash and SQL history](#bash-and-sql-history)

## Tools and connection

I ran the network checks from my local terminal against the address assigned to the lab machine. I used a browser to inspect its HTTP responses. Later terminal captures show commands running on the lab host, where the active account determined which files and processes I could access.

| Tool | What I used it to establish |
| --- | --- |
| Nmap | Which TCP services answered and what software they reported. |
| Gobuster and a browser | Which web path redirected, what its directory index exposed, and how the application responded to login and upload attempts. |
| SearchSploit and Exploit Database | Whether a published record named the product, version, and feature I had found. |
| GNU nano, PHP, and Python | Nano shows the PHP file I prepared. A later Python client reported authentication and upload activity. |
| Linux shell and MySQL client | Which user a process ran as, who owned relevant files, what Lucien's history contained, and what the database stored. |

## Walkthrough

### 1. Reconnaissance

Nmap found OpenSSH on TCP 22 and Apache on TCP 80. My scan used `-sV` for version detection and `-sC` for default scripts. I also used `-A`, which includes both checks along with OS detection and traceroute. The HTTP title identified the Apache2 Ubuntu Default Page. Opening the site in my browser reproduced that title and gave me a reason to look beyond the web root.

<details>
<summary>Service scan and first browser visit</summary>

![Nmap reporting OpenSSH and Apache, with the service versions and scan time visible](images/01-service-scan.png)

![The browser displaying the Apache2 Ubuntu Default Page](images/02-apache-home.png)

</details>

### 2. Web enumeration

I used Gobuster's `dir` mode to request paths from a wordlist. The `-u` option supplied the base URL and `-w` selected `directory-list-2.3-small.txt`. The result for `app` was HTTP 301, a redirect to the same path with a trailing slash. Following it opened a directory index containing `pluck-4.7.13/`. The page inside identified Pluck as the content management system and displayed an **admin** link in its footer.

![The application directory index showing the versioned Pluck folder, its timestamp, and the Apache footer](images/04-app-index.png)

I searched the local advisory catalog by product name using `searchsploit pluck`, then compared the entries with a browser search. The INCIBE search result described releases *before* 4.7.13. The Exploit Database title explicitly named 4.7.13 and the authenticated upload feature. That difference mattered when I decided which application behavior to examine.

<details>
<summary>Directory search, application page, and version research</summary>

![Gobuster returning a 301 redirect to the app directory](images/03-directory-result.png)

![The Dreaming page in Pluck with the admin link visible in the footer](images/05-pluck-page.png)

The catalog excerpt isolates the matching release from the other versions in the terminal listing.

![SearchSploit result naming authenticated file upload for Pluck CMS 4.7.13](images/06-catalog-title.png)

The browser excerpt keeps the advisory identifier and the wording of its version range together.

![INCIBE search result describing CVE-2020-29607 and versions before 4.7.13](images/07-advisory-result.png)

The archive excerpt preserves the title I compared with the installed version.

![Exploit Database record title naming the Pluck release and authenticated upload issue](images/08-archive-heading.png)

</details>

### 3. Pluck and the web account

The login page first returned **Password incorrect**. After several attempts it asked me to wait five minutes. A later login opened the administration dashboard, where Pluck also displayed an urgent update notice.

<details>
<summary>Incorrect password, cooldown, and administration dashboard</summary>

![Pluck rejecting a login attempt](images/09-login-error.png)

![Pluck displaying its five-minute login cooldown](images/10-login-cooldown.png)

![The administration dashboard showing the logged-in menu and update notice](images/11-admin-dashboard.png)

</details>

I first tried a PHP file prepared with RevShells. Pluck's file manager reported **Upload successful!** and a size of 283 bytes. That attempt ended at the upload receipt, so I switched to a Python client. Its status message reported successful authentication, and a command interface opened in the browser. There, `pwd` printed the application's files directory and `whoami` returned `www-data`, the web service account.

![Browser terminal excerpt showing pwd, its working directory, and whoami returning www-data](images/17-web-identity.png)

The identity excerpt keeps the two commands and their output together. The earlier upload receipt records only what the file manager accepted.

<details>
<summary>Two upload attempts and the resulting browser interface</summary>

The editor excerpts show the PHP opening tag and the helper that printed status messages. The connection settings and script body sit outside those excerpts.

![GNU nano editing PHP and the helper that prints a message](images/12-editor.png)

The chooser excerpts show the file manager's purpose and the control I used to select a file. The selected filename stays in the original.

![Pluck file manager instructions and Choose File control](images/13-file-picker.png)

The receipt excerpt keeps the size, type, and success message visible.

![Pluck confirming a 283-byte upload](images/14-upload-receipt.png)

The Python client's status line records the second attempt. Its invocation contained the login details.

![Client reporting successful authentication and the start of an upload](images/15-client-status.png)

The browser excerpt shows the console banner that appeared next. The separate identity check above shows what the console could actually do.

![Banner of the command interface that opened in the browser](images/16-browser-console.png)

</details>

### 4. Lucien

From the web account, `id` reported user and group 33, both named `www-data`. I used `uname -a` to identify the Linux environment and `cat /etc/passwd` to inspect its local account records. My first `sudo -l` check stopped because the web console lacked the terminal needed for a password prompt.

The home-directory listing contained the three names from the room. I then inspected the ownership of files in `/opt`. A readable test script owned by Lucien contained a password. My notes record using it to sign in as Lucien. This time `id` showed UID 1000 and `whoami` printed `lucien`. In that account's home directory, `ls -la` listed the flag file and the Bash and MySQL histories. I read the flag with `cat`.

<details>
<summary>Web account, file ownership, Lucien's identity, and the first flag</summary>

The service-account excerpt keeps the identity checks, environment, and terminal error in view.

![Web account identity, kernel information, sudo diagnostic, and the beginning of the local account list](images/18-service-account.png)

The directory excerpt shows the names and owners on the same lines.

![Long listing of the home directories for Death, Lucien, Morpheus, and Ubuntu](images/19-home-directories.png)

The test-file excerpt includes the ownership, the read command, and the first import. The credentials occur farther down in the source.

![Listing of opt and the opening of Lucien's test file](images/20-test-file.png)

The login excerpt starts at the first complete prompt and keeps both identity checks visible.

![id and whoami identifying Lucien in the new terminal session](images/21-lucien-identity.png)

![Lucien listing the home directory and reading the first flag, with its value blurred](images/22-lucien-flag.png)

</details>

### 5. Death

As Lucien, `sudo -l` listed a Python program that could run as Death. The `NOPASSWD` tag applied to that specific rule. In Lucien's Bash history I found a MySQL invocation with the database password on its command line. The MySQL welcome screen recorded a successful connection and warned about passing passwords that way.

In MySQL I selected the `library` database. `DESCRIBE dreams` showed two text columns, `dreamer` and `dream`. My first `SELECT` returned four rows, including Alice's “Flying in the sky.” I added a test record and read the table again. The client reported one row affected and five rows in the result.

The delegated program printed the dream records. Its handling of command-like text in the new record crossed a permission boundary. In the resulting shell, `id` showed a real user ID of 1000 (Lucien) and an effective user ID of 1001 (Death). The effective ID governs most file-access checks. That explains why `whoami` printed `death` while Lucien's name was still present in `id`. A separate capture shows the Death flag being read at a root prompt.

![Identity excerpt with id reporting Lucien as the real user and Death as the effective user, followed by whoami](images/28-death-identity.png)

<details>
<summary>Delegation, database evidence, and the Death flag</summary>

The permission excerpts pair the original `sudo -l` with the matching user and policy tag.

![Lucien listing sudo permissions and the rule prefix naming Death](images/23-delegated-user.png)

The history excerpts show the read command and the start of the MySQL entry. The second excerpt ends at the account name, before the inline password.

![Bash history output and the beginning of the MySQL client invocation](images/24-history-entry.png)

The session excerpt begins at MySQL's password warning and includes the server version and interactive prompt.

![MySQL client warning, server version, and prompt after connection](images/25-database-session.png)

![MySQL describing the dreams table and returning the four original rows](images/26-dreams-schema.png)

The database excerpts keep the write receipt, ordinary rows, and final count. The command-bearing field is outside the excerpts. The identity excerpt above starts at `id` so the real and effective IDs can be read side by side.

![MySQL reporting one affected row and five rows on readback](images/27-row-accepted.png)

![Root prompt reading the Death flag, with the surrounding command and connection messages visible](images/29-death-flag.png)

</details>

### 6. Morpheus

I examined the files in Morpheus's home directory. The backup script imported Python's `shutil.copy2` under the name `backup` and copied the `kingdom` file to a backup location. Reading the script explained which file it handled and what its completion message meant.

In the later identity capture, `id` reported an effective user ID of 1002 (Morpheus) and an effective group of Death. `whoami` returned `morpheus`. I then read the Morpheus flag. The room page marked all three submitted answers correct.

<details>
<summary>Backup script, Morpheus identity, and accepted answers</summary>

The backup excerpt keeps the ownership listing next to the script I read. Its final line is the message the script would print after the copy.

![Morpheus's directory listing and restore script, including the source and destination of the copy](images/30-backup-script.png)

The final terminal excerpt starts at `id` and keeps `whoami`, the flag-read command, and the subsequent prompt at their original scale.

![Morpheus identity checks and flag read, with the flag value blurred](images/31-morpheus-identity.png)

![TryHackMe showing Correct Answer for Lucien, Death, and Morpheus with the submitted values blurred](images/32-room-answers.png)

</details>

## Bash and SQL history

These are excerpts from the account's saved histories. I preserved the space after `~/` in both read commands. It gave `cat` two arguments. The home directory produced the diagnostic, then the named file supplied the history entries. An ellipsis on its own marks a gap between original lines.

### Bash history

```console
$ cat ~/ .bash_history
cat: /home/lucien/: Is a directory
ls
cd /etc/ssh/
clear
nano sshd_config
…
ls -la
cat .bash_history
cat .mysql_history
…
history
exit
…
cd /opt
ls
clear
nano test.sh
…
mv test.sh test.py
ls -la
```

| Command in the shell evidence | What it means here |
| --- | --- |
| `pwd`, `cd`, `ls` | Print the working directory, change directories, and list entries. With `ls`, `-l` adds ownership and permissions and `-a` includes hidden files such as the histories. |
| `cat`, `nano` | Display file contents or open a file in an editor. A recorded editor invocation identifies the file someone opened. |
| `id`, `whoami`, `uname -a` | Show process user and group IDs, print the effective username, and display kernel and system information. |
| `sudo -l`, `sudo -u`, `su` | List the current user's delegation rules, request a command as another user, and request a different user session. The later identity output establishes which account was active. |
| `mysql -u`, `python3` | The MySQL client selects a database account with `-u`. Python runs a script under the permissions of the process that starts it. |
| `cp`, `chmod`, Bash | The test record contained shell operations. These utilities copy a file and change its permissions, and Bash interprets shell commands. |
| `mv`, `rm` | The saved history included a file rename and a removal command. A history line records what someone typed. |
| `clear`, `history`, `exit` | Clear the terminal display, display shell history, and leave the current shell. Clearing the screen leaves the history available. |

### SQL history

MySQL's history file encoded spaces as `\040`. I expanded them for readability and kept the table names and capitalization as recorded. One query used `dreamers`. The successful schema inspection and four-row result name the table `dreams`. The brackets below stand in for test data in the write operations.

```console
$ cat ~/ .mysql_history
cat: /home/lucien/: Is a directory
_HiStOrY_V2_
use library;
INSERT INTO dreams (dreamer, dream) VALUES ([test values]);
select * from dreams;
DELETE FROM dreams WHERE dream LIKE [pattern];
exit
use library;
select * from dreamers;
show tables;
select * from dreams;
UPDATE dreams SET dream = REPLACE((dreamer, 'whoami', 'changingData');
UPDATE dreams SET dream = 'Changed' WHERE dream = [test value];
FLUSH PRIVILEGES;
exit
use library;
show tables;
select * from dreams;
UPDATE dreams SET dream = 'Changed' WHERE dream = [test value];
select * from dreams;
exit
```

| SQL in the evidence | What it means here |
| --- | --- |
| `USE`, `SHOW TABLES`, `DESCRIBE` | Select a database, list its tables, and inspect the columns in one table. The schema screenshot shows `varchar(50)` for `dreamer` and `varchar(255)` for `dream`. |
| `SELECT * FROM dreams` | Read all columns from the table. The before-and-after counts show when its contents changed. |
| `INSERT`, `UPDATE`, `DELETE` | Add, change, or remove rows. `WHERE` filters the affected rows and `LIKE` matches a pattern. The recorded `REPLACE` expression, intended to substitute text, has an unmatched opening parenthesis. |
| `FLUSH PRIVILEGES`, `exit` | Ask MySQL to reload its grant tables, then leave the client. The history records the request. The captured write receipt belongs to the inserted row. |

## Lessons learned

- **An upload receipt and an identity check answer different questions.** Pluck recorded the size of the accepted file. The later `whoami` output established which operating-system account handled commands.
- **A test script and a command history can both disclose credentials.** Removing a password from the current invocation leaves earlier copies in scripts and saved history. Passing the password through a prompt avoids adding another copy to shell history.
- **Stored text can reach a more privileged process.** A database can accept a value as ordinary text while a second program interprets it as a command. The reader should handle the value as data and use a file or process API appropriate to the intended operation.

## Conclusion

The redirect explained where to look after the default Apache page. File ownership and the histories connected the application to the Linux accounts, and the real and effective IDs let me interpret each later terminal correctly. The three green answer indicators on the room page close the record.

## References

- Room objectives and submission page. [TryHackMe · Dreaming](https://tryhackme.com/room/dreaming)
- Service detection and directory enumeration. [Nmap manual](https://nmap.org/book/man-version-detection.html) · [Gobuster](https://github.com/OJ/gobuster)
- Upload controls and handling untrusted text in operating-system calls. [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) · [OWASP OS Command Injection Defense Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html)
- Client password handling and the backup helper used in the room. [MySQL Reference Manual](https://dev.mysql.com/doc/refman/8.4/en/password-security-user.html) · [Python documentation for shutil.copy2](https://docs.python.org/3/library/shutil.html#shutil.copy2)
- The supplied background reading included Dreaming write-ups from three collections. The command output and screenshots above come from my own session. [CyberSecFun](https://cybersecfun.pythonanywhere.com/) · [HumbleOp's WriteUps](https://github.com/HumbleOp/WriteUps) · [RootNotebook](https://rootnotebook.com/)
