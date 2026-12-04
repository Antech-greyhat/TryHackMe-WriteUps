# OhSINT | TryHackMe Write-up

![TryHackMe room banner showing the OhSINT challenge title and a 60-minute estimate](images/room-banner.png)

OhSINT starts with a single JPEG. A name embedded in the file leads to a social profile and a GitHub repository. Their public posts and links provide enough evidence to answer seven questions about the challenge persona, including the name of a Wi-Fi network and a clue hidden in a blog’s HTML. [TryHackMe room](https://tryhackme.com/room/ohsint)

**By Antech** · **Open-source intelligence** · **Beginner**

> This walkthrough contains all seven quiz answers. The accounts, posts, and password clue are part of the TryHackMe exercise.

## What is OSINT?

**Open-source intelligence (OSINT)** is the collection and analysis of publicly available information to answer a specific question. Here, *open source* refers to the availability of the information, independent of any software license. A public profile, a repository README, a blog post, and a wireless observation database can all provide clues. [ODNI OSINT Strategy](https://archive.dni.gov/files/ODNI/documents/IC_OSINT_Strategy.pdf)

A **pivot** is a move from one source to another using a clue, such as searching for a username found in image metadata. Similar usernames provide leads. A direct link between sources or an exact identifier match provides stronger evidence. In this room, the repository links back to the X account and points directly to the blog. Those links give us a reason to follow both sources.

## Tools and setup

Join the room and download the original image using **Download Task Files**. Save the JPEG as `thm.jpg` to match the commands and open a terminal in the directory that contains it. If you keep the download’s filename, substitute it in the commands and quote it if it contains spaces. The PNG files in this write-up are captures of the investigation. Download the JPEG from the room when reproducing the metadata step. [TryHackMe room](https://tryhackme.com/room/ohsint)

| Tool or source | What it does here | Setup |
| --- | --- | --- |
| ExifTool | Reads metadata, which is information stored alongside the image pixels. | Install it with a command below or use the [official installer](https://exiftool.org/install.html). |
| Search engine and X | Finds public pages by username. The X profile displays the avatar and the account’s own post contains the Wi-Fi clue. | Use a web browser. Search visibility and sign-in prompts can vary. |
| GitHub | Hosts `people_finder`. Its `README` is the project introduction that GitHub displays on the repository page. | Open the public repository in a browser. |
| WiGLE | Searches a map and database built from submitted observations of wireless networks. | Use the [WiGLE website](https://wigle.net/). Follow its sign-in prompt if the search requires an account. |
| WordPress and browser page source | WordPress hosts the blog. The browser’s source view displays the HTML markup served by the page, including text obscured by styling. | Use your browser’s **View Page Source** command. |

| Platform or purpose | Command | What it does |
| --- | --- | --- |
| Kali, Debian, or Ubuntu | `sudo apt update` | Refreshes the package index. `sudo` runs the command with administrative privileges. |
| Kali, Debian, or Ubuntu | `sudo apt install libimage-exiftool-perl` | Installs the Debian-family package that provides the `exiftool` executable. |
| macOS with Homebrew | `brew install exiftool` | Installs ExifTool from the Homebrew formula. |
| Linux or macOS | `exiftool -ver` | Prints the installed version. The lab capture shows `13.55`. |
| Windows PowerShell | `.\exiftool.exe -ver` | Prints the version after setup. Run it from the directory containing `exiftool.exe`. |

On Windows, download and extract the official package, rename `exiftool(-k).exe` to `exiftool.exe`, and keep the supplied `exiftool_files` folder alongside it. Use the executable’s full path if you run it from the image directory without adding it to `PATH`. `PATH` is the list of directories the shell searches for commands. [ExifTool installation guide](https://exiftool.org/install.html) · [Homebrew formula](https://formulae.brew.sh/formula/exiftool) · [Debian package](https://packages.debian.org/stable/libimage-exiftool-perl)

## Investigation roadmap

Start by [extracting the image metadata](#extract-the-image-metadata). Use the `Copyright` value as the search term for [finding the public accounts](#find-the-public-accounts), then follow the quiz in order.

| Question | Evidence to follow |
| --- | --- |
| [1. Avatar](#1-what-is-this-users-avatar) | X profile picture |
| [2. City](#2-what-city-is-this-person-in) | GitHub README and the location of the Wi-Fi observation |
| [3. Wi-Fi network name](#3-what-is-the-ssid-of-the-wap-he-connected-to) | X post, then a matching WiGLE record |
| [4. Personal email address](#4-what-is-his-personal-email-address) | GitHub README contact line |
| [5. Site hosting the email address](#5-what-site-did-you-find-his-email-address-on) | GitHub repository page |
| [6. Holiday destination](#6-where-has-he-gone-on-holiday) | WordPress post linked from the repository |
| [7. Password](#7-what-is-the-persons-password) | HTML source of the same blog post |

## Extract the image metadata

Run ExifTool against the original JPEG. The commands below read its metadata without writing changes to the file. JPEG metadata can include camera settings, author or copyright information, and GPS (Global Positioning System) coordinates. **EXIF** stands for *Exchangeable Image File Format* and **XMP** stands for *Extensible Metadata Platform*. Both are formats used to store metadata. The full command can also report file system attributes and composite values calculated from other tags. [ExifTool command-line documentation](https://exiftool.org/exiftool_pod.html)

| Command | What to expect |
| --- | --- |
| `exiftool thm.jpg` | The full report used in the capture. Look for `Copyright`, the GPS fields, and file type information. |
| `exiftool -FileType -ImageSize -Copyright -GPSLatitude -GPSLongitude thm.jpg` | A shorter report. Each `-TagName` requests one field so you can focus on the relevant clues. |
| `exiftool -a -G1 -s -Copyright -GPSLatitude -GPSLongitude thm.jpg` | Shows where the values came from. `-a` allows duplicate tags, `-G1` labels their specific metadata groups, and `-s` prints short tag names. |

Relevant lines from the full report are transcribed below.

```text
ExifTool Version Number         : 13.55
File Name                       : thm.jpg
File Modification Date/Time     : 2026:11:30 14:03:21+03:00
File Type                       : JPEG
XMP Toolkit                     : Image::ExifTool 11.27
GPS Latitude                    : 54 deg 17' 41.27" N
GPS Longitude                   : 2 deg 15' 1.33" W
Copyright                       : OWoodflint
Image Size                      : 1920x1080
```

| Output field | How to interpret it |
| --- | --- |
| `File Type` and `Image Size` | The input is a JPEG with 1,920 by 1,080 pixels. |
| `ExifTool Version Number` and `XMP Toolkit` | The first identifies the tool running the command. The second is a value stored with the image’s XMP data. |
| `File Modification Date/Time` | The file’s last modification time according to the local file system. Use a capture-time tag such as `DateTimeOriginal` when you need the time the camera recorded. |
| `GPS Latitude` and `GPS Longitude` | A position recorded in the file, expressed in degrees, minutes, and seconds. `N` means north of the equator and `W` means west of the prime meridian. The quiz city needs evidence about the person, so use the profile and network clues below. |
| `Copyright` | A text field that supplies the search term `OWoodflint`. Since metadata can be changed, verify the connection through the public pages. |

![ExifTool output for thm.jpg with the Copyright value OWoodflint highlighted and both GPS tags visible](images/exiftool-metadata.png)

## Find the public accounts

1. Search the web for `OWoodflint`. Surround the handle with quotation marks if the search engine mixes in unrelated results.
2. Open the X result for `@OWoodflint` and the GitHub result for `OWoodfl1nt/people_finder`. The GitHub owner spells the handle with the digit `1` where the X handle has the letter `i`.
3. Check the GitHub README itself. Its “Follow me on twitter” line names `@OWoodflint`, giving a direct link between the two clues. The search result is a lead. Use the pages themselves to verify the quiz answers. [X profile](https://x.com/OWoodflint) · [GitHub repository](https://github.com/OWoodfl1nt/people_finder)

![Search results for OWoodflint showing an X profile and the OWoodfl1nt people_finder repository](images/account-search.png)

## Walkthrough

### 1. What is this user's avatar?

1. Open the X profile for the handle found in the JPEG metadata.
2. Look at the round profile picture, also called an **avatar**. The capture shows a gray cat. [X profile](https://x.com/OWoodflint)

**Answer** `cat`

![X profile for @OWoodflint showing a gray cat as its avatar](images/x-avatar.png)

### 2. What city is this person in?

1. Open the `people_finder` repository and scroll to the README.
2. Read the opening line, “Hi all, I am from London.” That is a direct statement about the persona’s home city. [GitHub repository](https://github.com/OWoodfl1nt/people_finder)
3. Cross-check the city with the WiGLE result in [Question 3](#3-what-is-the-ssid-of-the-wap-he-connected-to). The X post describes receiving the network from home, and the recorded observation is in central London. This supports the room’s city answer. The README describes where the persona is from, and the WiGLE record concerns an access point observed at a past date.

**Answer** `London`

![The people_finder README says I am from London and names the matching X handle](images/github-city.png)

### 3. What is the SSID of the WAP he connected to?

A **wireless access point (WAP)** provides Wi-Fi access. An **SSID** (*Service Set Identifier*) is the network name you see when choosing Wi-Fi. Multiple access points can advertise the same SSID. A **BSSID** (*Basic Service Set Identifier*) identifies one access point’s instance of the network. It is usually a 48-bit MAC (*Media Access Control*) address written as six pairs of hexadecimal digits. Hexadecimal uses `0` through `9` and `A` through `F`. One physical access point can advertise more than one BSSID. [Microsoft reference for wireless scan results](https://learn.microsoft.com/en-us/windows/win32/api/wlanapi/ns-wlanapi-wlan_bss_entry)

1. Read the X post about getting free Wi-Fi from home. It gives the BSSID `B4:5D:50:AA:86:41`.

   ![X post giving the BSSID B4:5D:50:AA:86:41 for a Wi-Fi network the persona could receive at home](images/x-bssid.png)

2. Open WiGLE’s map search, enter `B4:5D:50:AA:86:41` in the **BSSID** field, and apply the filter. Leave the SSID field empty because the network name is what you want to discover. [WiGLE](https://wigle.net/)

   ![WiGLE map filter with the BSSID entered and a result marker near London](images/wigle-bssid-filter.png)

3. Zoom in on the result and open its network details. Confirm that the BSSID displayed in the pop-up matches the post character for character. Read the **SSID** from that same record.

| WiGLE output | Observed value | What the field records |
| --- | --- | --- |
| SSID | `UnileverWiFi` | The observed network name. |
| BSSID | `B4:5D:50:AA:86:41` | The identifier that links this observation to the post. |
| Latitude and longitude | `51.508, -0.132` | The rounded map location shown in the pop-up. Negative longitude is west. |
| First and last time | `2017-10-10 21:00 UTC` and `2020-11-17 11:00 UTC` | The first and last observation timestamps shown in this capture. The `Z` suffix indicates UTC (Coordinated Universal Time). |
| Channel and encryption | Channel `1`, `wpa2` | The recorded radio channel and advertised Wi-Fi security protocol. Channel 1 is in the 2.4 GHz band. WPA2 is Wi-Fi Protected Access 2. |
| Quality of Signal and address | `7`, City of Westminster | WiGLE also displays a signal-quality value and a street label for the mapped observation. The BSSID is the field that ties the result to the X post. |

The lookup links a public clue to a historical wireless observation. It gives the room’s network name and supports the London location. An observation is evidence about the network at the recorded time. The X post supplies the claim about receiving it from home.

**Answer** `UnileverWiFi`

![WiGLE network details showing SSID UnileverWiFi and the exact BSSID from the X post](images/wigle-network-details.png)

### 4. What is his personal email address?

1. Return to the `people_finder` README on GitHub.
2. Find the line inviting collaborators to get in touch. The complete address is displayed as the link text. The part before `@` is the mailbox name and the part after it is the email domain. Read both from the repository. [GitHub README](https://github.com/OWoodfl1nt/people_finder#readme)

**Answer** `OWoodflint@gmail.com`

![The people_finder README invites contributors to email OWoodflint@gmail.com](images/github-email.png)

### 5. What site did you find his email address on?

Look at the page containing the contact line. The README reached via Question 4 is part of a repository hosted at `github.com`. This question asks for the publication source. The address itself uses Gmail as its email provider. [GitHub repository](https://github.com/OWoodfl1nt/people_finder)

**Answer** `GitHub`

![GitHub search result for the people_finder repository showing the email in the result preview](images/account-search.png)

The README screenshot in [Question 4](#4-what-is-his-personal-email-address) confirms the address on the source page.

### 6. Where has he gone on holiday?

1. Follow the WordPress link at the bottom of the GitHub README, visible in the [Question 2 screenshot](images/github-city.png).
2. Read the post titled **Hey**. The author writes “Im in New York right now,” and says the blog will be updated with new photos. Use the location stated at the time of the post. [WordPress post](https://oliverwoodflint.wordpress.com/2019/03/03/the-journey-begins/)

**Answer** `New York`

![The WordPress post Hey says the author is in New York](images/wordpress-holiday.png)

### 7. What is the person's password?

1. With the WordPress post open, open **View Page Source** from the browser menu or the page’s context menu. In many desktop browsers, `Ctrl+U` opens it on Linux or Windows. Page source shows the HTML the browser received. **HTML** (*HyperText Markup Language*) identifies content such as paragraphs. **CSS** (*Cascading Style Sheets*) controls presentation, including text color. The browser can receive a paragraph even when its styling makes it difficult to see. [Firefox View Source documentation](https://firefox-source-docs.mozilla.org/devtools-user/view_source/index.html)
2. Use the browser’s **Find** function (`Ctrl+F` on Linux or Windows, `Command+F` on macOS) to locate `Im in New York right now` in the source. Inspect the paragraph immediately after that line in the post’s content.
3. The paragraph has an inline style of `color:#ffffff`. `#ffffff` specifies white text, which blends into the blog’s white background. The clue remains in plain text between the opening `<p …>` and closing `</p>` tags. Read it exactly as shown, including capital letters, the digit `0`, and the final `.!`. [MDN CSS `color` reference](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color)

```html
<p style="color:#ffffff;" class="has-text-color wp-block-paragraph">pennYDr0pper.!</p>
```

**Answer** `pennYDr0pper.!`

![WordPress page source showing the highlighted password clue inside a paragraph styled with white text](images/wordpress-source.png)

## Cybersecurity lessons learned

- **Review metadata before publishing.** The JPEG carried a username and GPS coordinates alongside the visible image. Check the actual file you intend to share, remove unnecessary metadata from a publication copy, and inspect the export again. Preserve the original separately if it is evidence. [ExifTool documentation](https://exiftool.org/exiftool_pod.html)
- **Audit what public sources reveal together.** The GitHub README connected a handle, a personal email address, and a blog. Combined with public posts, those details give someone material for convincing impersonation or phishing. When publishing on behalf of a project, use a dedicated contact address and review which personal profiles and location details the project links to.
- **Record the source, date, and limits of each finding.** The GitHub README gives a self-reported hometown. The WordPress post describes travel at the time it was written. The exact BSSID match ties the X post to a dated Wi-Fi observation. In a security report, preserve the URL, the time you collected the evidence, and the observation date where available so a reviewer can judge what each source supports.
- **Treat secrets sent to a browser as exposed.** The blog delivered the password clue in its HTML, and the text color changed only its appearance. Keep credentials server-side and check the responses your application actually serves. If a real credential is exposed this way, revoke or rotate it and review related access logs. [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## Conclusion

One metadata field was enough to connect the JPEG to the challenge persona’s public profiles. Direct links between pages and an exact BSSID match let me verify the pivots and answer the seven questions. In a real exposure assessment, I would report this evidence chain alongside the controls that would have interrupted it, starting with reviewing the exported image and removing secrets from the content served to browsers.
