# Open House | TryHackMe Write-up

![Open House room banner with the exercise premise](images/room-banner.png)

**By Antech** · **Open-source intelligence (OSINT)**

## Room introduction

In Open House, a security analyst investigates how someone could write personalised phishing emails using details anyone could find. The exercise uses the fictional Wareville Gazette website and asks you to trace a username from an archived PDF to a staff member. [TryHackMe room](https://tryhackme.com/room/osint-aoc2026-ux3m6ejgdy)

## Notes from the room

- **Open-source intelligence (OSINT)** uses publicly available information to answer a question. A staff directory can reveal how a workplace is organised, who handles which topics, and how readers contact them.
- **Metadata** describes a file and can be read separately from its visible contents. Photos may store capture dates and GPS coordinates. Documents can store an account name and the software used to create them.
- People often reuse **usernames** across services. A matching handle gives you a lead to check against another source. In this room, that source is the Gazette's contributor archive.

## Walkthrough

### 1. Start with the staff directory

In Firefox on the AttackBox, open `http://MACHINE_IP` using the IP address assigned by TryHackMe. Select **Our Team**. The directory lists names, roles, and work email addresses. This page gives you a staff record to check once you have a name from the report investigation.

![The Gazette's Our Team directory with the matching staff member's name and address blurred](images/staff-directory.png)

### 2. Read the crawler rules

Open `/robots.txt` on the same host. The file supplies these rules to crawlers.

```text
User-agent: *
Allow: /
Disallow: /archive/
```

The wildcard group gives crawlers a default policy. The more specific `Disallow: /archive/` takes precedence over `Allow: /` for that path. Crawler rules guide automated requests. The server determines whether a visitor can open the page. [Robots Exclusion Protocol, RFC 9309](https://www.rfc-editor.org/rfc/rfc9309)

![The Gazette's robots.txt file with a Disallow rule for the archive](images/robots-txt.png)

### 3. Find the archived report

Open `/archive/` on the same host. The server loads the unlinked **Contributor Archive**, which explains that the Gazette uses byline handles in its copy system and on filed documents. Under **Filed documents**, open **Annual Report 2025 (PDF)** and download it.

![The Contributor Archive showing the report link with the matching contributor's handle and name blurred](images/contributor-archive.png)

![The Wareville Gazette Annual Report 2025 opened in the browser](images/annual-report.png)

### 4. Read the PDF metadata

Firefox on the AttackBox saves the file in `~/Downloads`. Run the preinstalled ExifTool on the download.

```bash
exiftool ~/Downloads/WarevilleGazetteAnnualReport2025.pdf
```

The terminal capture shows the same check with the local filename `report.pdf`. The `Creator` and `Producer` fields both name Microsoft Word. The `Author` field holds the username to look up. [ExifTool command-line documentation](https://exiftool.org/exiftool_pod.html)

![ExifTool output highlighting the PDF Author field with its value blurred](images/exiftool-metadata.png)

### 5. Verify the match

Return to the **Contributor Archive** and use Firefox's Find in Page (`Ctrl+F`) to search for the exact username from `Author`. Read the full name at the start of the matching profile and check it against **Our Team**. The profile ties the username to a name, and the staff table confirms that name belongs to someone at the Gazette.

## Answer verification

TryHackMe marked all three responses correct.

![All three Open House questions marked correct with the submitted answers blurred](images/room-questions.png)

## Lessons learned

- Apply access controls to internal pages and documents. Listing an internal path in a public crawler file makes the path discoverable.
- Inspect the exported PDF before publishing it. An account name can survive in the `Author` field after the document has been edited for public release.
- Review what the contact page needs to disclose. A shared desk address can help readers reach the right team and reduce exposure of individual work addresses.

## Conclusion

The report's author field linked a routine circulation report to a contributor profile and a staff record. Reviewing the Gazette website and its downloadable files together would surface the association a reader could make.
