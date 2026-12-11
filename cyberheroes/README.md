# CyberHeroes | TryHackMe Write-up

**By Antech** · **Web application security**

CyberHeroes invited me to join its club if I could find a way to log in. A few guesses at the portal got me nowhere. The question that moved the investigation forward was a simpler one. Which part of the application had just decided my password was wrong? [TryHackMe room](https://tryhackme.com/room/cyberheroes)

## Tools and connection

I connected my Kali Linux machine to the TryHackMe VPN, then deployed the target. The room capture shows the lab machine on, the AttackBox off and, at the bottom, the accepted answer from the end of the session.

![TryHackMe task showing the lab machine running and the Correct Answer indicator beside the blurred submission](images/01-room-task.png)

| Tool | What I used it for |
| --- | --- |
| Nmap | Identify the services listening on the assigned machine and read the HTTP page title. |
| Firefox and its Developer Tools | Explore the site, observe login attempts and read the source that the browser received. |
| GNU nano and Python | Save the login script locally and check a string transformation against the original text. |

## From the service scan to the login page

This was my Nmap command. `<lab-host>` stands for the address assigned to this session.

```bash
nmap -sS -sV -Pn -A <lab-host>
```

| Option | What it did in this scan |
| --- | --- |
| `-sS` | Used TCP SYN probes to identify listening ports. |
| `-sV` | Probed the open ports for service and version details. |
| `-Pn` | Treated the host as online and skipped host discovery. |
| `-A` | Enabled OS detection, version detection, default scripts and traceroute. It already includes the version detection I requested with `-sV`. |

Nmap reported 998 closed TCP ports and two open ones. SSH on `22/tcp` identified itself as OpenSSH 8.2p1 with Ubuntu package revision `4ubuntu0.4`. On `80/tcp`, Apache returned the header `Apache/2.4.48 (Ubuntu)` and the page title `CyberHeros : Index`. That title connected the web service to the room. I opened it in Firefox.

![Nmap output showing the SSH and Apache service rows, the HTTP title and the scan options](images/02-nmap-services.png)

I started at Home, looked through the main index and its About section, and inspected the source as I went. The side menu led to Login. Having seen how the ordinary pages worked, I had a specific interaction to follow when the login form rejected my first few guesses.

![CyberHeroes index showing the Home, About and Login navigation and the start of the About Us section](images/03-site-index.png)

## Who checked the password?

I watched the Network panel for a login request, looked in the Console and checked the cookies for clues about how the site identified me. I went back to the page source and scrolled past the end of the main content, looking for a comment I might have missed. There was a whole function there called `authenticate()`.

![Firefox source view with the comparison inside authenticate highlighted and its two stored values blurred](images/04-login-source.png)

The function read the `uname` and `pass` input elements. It compared the first value with a fixed username and the second with the result of a helper called `RevereString`, spelled that way in the source. The two comparisons were joined by a single bitwise `&`. Here the comparisons produced booleans, which the operator converted to zero or one. Both had to be true to enter the success branch. A failed comparison reached the alert I had seen.

For a moment I wondered if the portal was a honeypot. It seemed an odd entrance policy for a club called CyberHeroes to hand every visitor the code *and* both sides of the password check. I saved the script so I could read that comparison alongside the request it controlled.

![The saved login script in nano showing the reversal helper, request callback and failure alert together](images/05-saved-login-script.png)

```javascript
const RevereString = str => [...str].reverse().join('');
```

`[...str]` expands the string into an array of Unicode code points. `.reverse()` flips their order, and `.join('')` puts them back into a string with nothing between them. For the ASCII text in this room, applying the same operation twice restores the original text. That makes the stored value obfuscation. The browser already has both the input and the rule needed to read it, with no secret key involved.

## What my Python helper actually found

My terminal records `python scan.py script.js`. I had copied the login page’s script block into `script.js`. My local `scan.py` read that file as text and used regular expressions to group the matches. These are the lines from my script that handled a string matched in a call to the reversal helper.

```python
for value in reversed_values:
    results["reversed_strings"].append(value)
    results["passwords"].append(value[::-1])
```

The slice `[::-1]` walks from the end of the string to the beginning in steps of one. Printing the stored and recovered forms under separate headings let me check the order without hand-copying the characters a second time.

![The original scan.py open in nano, showing the local file read and the sections printed in the report](images/06-python-helper.png)

![Terminal output with the username section empty, both password forms blurred and the request fragments and function name visible](images/07-python-output.png)

The empty **USERNAMES** section was worth keeping. My pattern looked for names such as `uname` or `username` before `.value`. The page assigned the input to `a` and then compared `a.value`, so I got the username from reading the JavaScript. The helper recovered the password and listed filename fragments. It worked entirely on the saved file. The flag appeared later in the browser.

## Following the response

The success branch used JavaScript’s `+` operator to join a fixed prefix, the two input values, separators and a text-file extension. The filename had the shape `<prefix>_Flag_<username>_<password>.txt`. That explained why the Python output contained pieces of a name while the browser showed a single resource.

The script opened an asynchronous `GET` with `XMLHttpRequest` and called `send()`. Its callback waited for `readyState == 4`, meaning the request had finished, and `status == 200`, meaning the server reported HTTP success. It then put `responseText` into the page element with the ID `flag`, cleared the contents of `todel` and removed `rm`. The congratulations message came from that response.

![The resource displayed as its own document, with the congratulations text readable and the answer blurred](images/08-resource-response.png)

I returned to the portal, entered the recovered credentials and saw the same message inside the page. It read “Congrats Hacker, you made it !!” Seeing both views explained one last detail. The portal supplied the panel and the server supplied its contents.

![The successful login showing the server’s congratulations inside the CyberHeroes page, with the flag blurred](images/09-login-result.png)

## Security findings

| Finding | What the evidence supports |
| --- | --- |
| Client-side authentication and hardcoded credentials | The page delivered the comparison, the expected username and a reversible password before login. The closest OWASP Top 10 (2021) category is **A07 – Identification and Authentication Failures**. A service should verify credentials on the server against a salted password hash and establish a server-validated session. [OWASP A07](https://owasp.org/Top10/2021/A07_2021-Identification_and_Authentication_Failures/) |
| Information disclosure through the URL | The browser put the input values into a filename. On a deployment that logs request paths, those logs could record the password too. A protected resource can use an identifier independent of credentials and check the caller’s session on each request. |
| Authorization of the resource | The direct view establishes what my browser received in that session. The capture does not establish which cookies accompanied it or how the server would respond to a caller without permission. If the server also serves the resource to such a caller, that is **A01 – Broken Access Control**. [OWASP A01](https://owasp.org/Top10/2021/A01_2021-Broken_Access_Control/) |

## Lessons learned

I spent longer guessing at the form than it took to read the function behind it. I now look at the Network panel and page source together. One shows the traffic, and the other can explain why a particular input produces a request or just a dialog. The blank field in my Python output gave me a second habit worth keeping. When a pattern finds nothing, check how the source names the value before drawing a conclusion.

## Conclusion

“Have Joined Cyber Heroes” was my translation of that final welcome. Apparently the club’s entrance exam was reading the JavaScript.

## References

- Room objective and task. [TryHackMe · CyberHeroes](https://tryhackme.com/room/cyberheroes)
- How Nmap obtains service and version information. [Nmap reference guide](https://nmap.org/book/man-version-detection.html)
- Request completion states used by the callback. [MDN · XMLHttpRequest.readyState](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readyState)
- Sequence slicing in Python. [Python documentation](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)
