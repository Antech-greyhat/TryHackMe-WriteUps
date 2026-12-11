# Corridor | TryHackMe Write-up

![TryHackMe room banner for Corridor](images/room-banner.png)

**By Antech** · **Web application security**

## Room introduction

Corridor presents a hallway of clickable doors. The room asks for a flag and points to the hexadecimal references in the door URLs as a clue. I investigated how those references were formed and what the server would return beyond the doors shown in the hallway. [TryHackMe room](https://tryhackme.com/room/corridor)

## Tools and connection

I opened the web application in a browser on the address assigned to my TryHackMe instance. I ran the hash analysis locally on the values I recorded from the browser.

| Tool | Role in the room |
| --- | --- |
| Web browser | Opened doors, displayed their URL references, and showed the server's responses. |
| `hash-identifier` | Listed possible hash formats for the first copied reference. |
| John the Ripper | Tested candidate inputs offline against the observed door hashes. |
| `md5sum` | Computed MD5 digests locally for my manual checks. |

## Walkthrough

### Inspect a visible door

I started by opening a door from the corridor homepage. The last part of the new URL was a 32-character hexadecimal string, which I copied into `hash-identifier`.

![The Corridor application's homepage showing the available doors](images/corridor-homepage.png)

The tool listed MD5 among the possible formats. An MD5 digest is 128 bits, commonly written as 32 hexadecimal characters. The output listed another format with the same appearance, so the length and character set gave me a hypothesis to verify.

![hash-identifier listing MD5 as a possible match for a visible door reference](images/hash-identification.png)

### Recover numeric inputs from door hashes

I used John the Ripper to check the door references offline. The captured sessions show John matching `8`, `1`, and `2` by hashing candidates from `rockyou.txt` in its raw MD5 mode. My notes also record recovering `10` from a separate door hash. The matches supported the hypothesis that the references came from hashing the decimal digits.

![John the Ripper recording raw MD5 matches for 8, 1, and 2](images/john-hash-recovery.png)

### Generate hashes by hand

I then used `md5sum` to generate digests by hand. The `-n` in `echo -n` suppresses the trailing newline, so `md5sum` receives just the characters I typed. A newline adds a byte and changes the digest. With the same input bytes, MD5 always returns the same digest.

The longer terminal capture records several of my local checks, including recomputing the digest for `10`.

![Terminal excerpt showing manual MD5 calculations for 2, 3, 5, and 10](images/manual-hash-checks.png)

### Reconsider the range and verify the result

I started with higher values. My checks for `15` and `14` challenged the assumption that the pattern would continue past the visible doors.

![Terminal excerpt showing the digests I generated for 15, 14, and 13](images/higher-candidate-hashes.png)

I changed direction and checked the lower boundary manually, comparing the browser responses one at a time. A boundary case returned an unlisted page containing the flag.

![The unlisted browser page with the flag value and protected route segment covered](images/flag-page.png)

I submitted the value from that page, and TryHackMe marked it correct.

![Corridor task showing the Correct Answer indicator with the flag value covered](images/room-completion.png)

## Vulnerability analysis

The application returned the flag page based on the object reference supplied in the URL. The page was outside the visible navigation and was meant to be restricted. Returning it on the strength of a client-supplied reference is an insecure direct object reference (IDOR), a form of broken access control.

For the references I examined, the small input space made the digests predictable. Guessing a short input and matching its digest works with MD5 as designed. Hashing determines the form of the reference, while authorization requires a server-side decision about whether this requester may read that specific object. The application should enforce that decision before serving any door page.

## Lessons learned and conclusion

I learned to test the reference format and the range of usable values as separate hypotheses. The matches explained the observed format. The higher guesses showed why that evidence alone was insufficient to establish the range.

Boundary cases matter in an access-control review because they can reach records that tests following the visible navigation would miss. A regression test should check an allowed read and a denied read, including an unlisted object and a record at the edge of the expected ID range.

## References

- [TryHackMe · Corridor](https://tryhackme.com/room/corridor)
- [Kali Linux · hash-identifier](https://www.kali.org/tools/hash-identifier/)
- [Openwall · John the Ripper](https://www.openwall.com/john/)
- [GNU Coreutils · md5sum](https://www.gnu.org/software/coreutils/manual/html_node/md5sum-invocation.html)
- [OWASP · Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html)
