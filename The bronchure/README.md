# The Brochure | TryHackMe Write-up

![The Brochure room banner with its hotel investigation premise and 20-minute estimate](images/room-banner.png)

**By Antech** · **Open-source intelligence** · **Easy**

## Room introduction

The Brochure is an OSINT room from TryHackMe’s Hacker Holidays event. It starts with a PNG advertising the fictional Byte Lotus Hotel. The briefing hints at an AI fingerprint in the hero image and asks you to trace the brochure to a hidden social account and recover a flag. [TryHackMe room](https://tryhackme.com/room/hh-thebrochure-081f3e36)

**Open-source intelligence (OSINT)** uses publicly available information to answer a question. A **pivot** uses a clue from one source to find the next. In OhSINT, a copyright field in the supplied JPEG gave me a username to look up. Here, the brochure’s printed clues led to the resort’s Instagram account, where the **Following** list gave me the next lead. [OhSINT write-up](../ohsint/README.md)

## Tools and setup

Use **Download Task Files** in the room to get the original `thebrochure.png`. Open a terminal in the directory containing the file. Run the metadata check on the room download so you are inspecting the supplied PNG. [TryHackMe room](https://tryhackme.com/room/hh-thebrochure-081f3e36)

| Tool or source | What it did |
| --- | --- |
| ExifTool | Read the PNG’s metadata. On Debian, Ubuntu, or Kali, the package is `libimage-exiftool-perl`. |
| Instagram | Showed the resort’s posts, its Following list, and the three posts on Vera’s account. |
| Text editor and `base64` | Joined the three fragments on one line and decoded the resulting text in a Linux terminal. |

[ExifTool installation guide](https://exiftool.org/install.html) · [GNU Coreutils Base64 documentation](https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html)

## Walkthrough

### 1. Inspect the original image

I started with a full metadata read, then asked ExifTool for a smaller set of fields that could identify the file or point to its creator.

```bash
exiftool thebrochure.png
exiftool -a -G1 -s -FileType -ImageSize -Gamma -Software -Artist -Copyright \
  -GPSLatitude -GPSLongitude -XMP:all -C2PA:all thebrochure.png
```

The first command prints the available metadata. The second allows duplicate results with `-a`, labels each field’s group with `-G1`, and uses short tag names with `-s`. It returned the following fields. [ExifTool command-line documentation](https://exiftool.org/exiftool_pod.html)

| Field | Observed value | What it tells us |
| --- | --- | --- |
| `FileType` | `PNG` | The format ExifTool detected. |
| `ImageSize` | `726 × 934` | The width and height in pixels. |
| `Gamma` | `2.2` | A rendering value related to how stored pixel values map to brightness. |

![ExifTool output showing the PNG dimensions, color settings, and gamma value](images/exiftool-metadata.png)

The creator, location, and provenance fields I checked returned no values. The AI fingerprint was a hint in the room introduction. The first usable lead in the file was printed near the bottom of the brochure. It mentions Instagram and names **Vera** as the concierge.

![Brochure excerpt with Find us on Instagram or not and a card naming Vera as the concierge](images/brochure-clues.png)

### 2. Find the resort on Instagram

I searched Instagram using the **Byte Lotus Resorts** name from the artwork. The profile `@thebytelotusresort` used the same branding and displayed the brochure in its post grid. The matching image tied the result to the room artifact. The profile showed **1 following**, giving me a single account to inspect. [Byte Lotus Resort profile](https://www.instagram.com/thebytelotusresort/)

![Byte Lotus Resort Instagram profile showing the matching brochure and one account in its Following count](images/resort-profile.png)

### 3. Follow the link to Vera

I opened **Following**, the list of accounts the resort follows. Its only entry was `@veratheconcierge`. Vera’s name matches the printed concierge clue, and her bio reads “Currently working for Byte Lotus Hotel.” The follow and the bio both support the connection within the room. [Vera’s profile](https://www.instagram.com/veratheconcierge/)

![The Byte Lotus Resort's Following list showing Vera's account](images/resort-following.png)

### 4. Reassemble the three fragments

Vera’s grid displayed three sunset images with a string split across them. Read them in the captured grid order, from left to right. Open each post to read the part at the edges because the profile thumbnails crop the text. Join the fragments into a single line in `code.txt`, keeping the original capitalization and the final `==`. The assembled input I checked was 48 characters long, including the padding.

![Vera's Instagram bio and the three posts in grid order, with the encoded fragments obscured](images/vera-post-grid.png)

The characters and trailing `==` suggested **Base64**, a reversible encoding that represents bytes as printable text. Base64 groups three input bytes into four characters. A trailing `=` fills an unused position when the final group is short. For example, `dHJhaWw=` decodes to `trail`. [RFC 4648, Section 4](https://www.rfc-editor.org/rfc/rfc4648#section-4)

### 5. Decode and verify the result

On Linux, run the command below from the directory containing `code.txt`. The `-d` option decodes the input and prints the result to the terminal.

```bash
base64 -d code.txt
```

The assembled text decoded to a printable string in the expected `THM{…}` format. Submit the full string, including the braces, in the room’s answer field. [TryHackMe room](https://tryhackme.com/room/hh-thebrochure-081f3e36)

![Terminal showing the Base64 decode command and a thin white line through the flag text](images/flag-result.png)

## Cybersecurity lessons learned

- **Check the artwork as well as the metadata.** An export review should cover both embedded fields and visible copy. The printed resort name, platform hint, and staff role provided enough context to start this investigation.
- **Review what public account links disclose.** A brand’s Following list can connect it to a staff, partner, or secondary account. If the association is sensitive, review the public profiles together, including bios, tags, and follows.
- **Treat encoded material as readable.** Base64 is reversible with a standard decoder. In a real publishing workflow, splitting sensitive content across posts still leaves it exposed wherever the pieces can be collected.
- **Preserve the evidence that supports a pivot.** The matching brochure and the recorded follow relationship let a reviewer retrace the path. Capture the page URL and collection time when documenting a live assessment because profiles and follow lists can change.

## Conclusion

The flag was recoverable because the room’s published sources could be read together. The brochure pointed to a brand account, the account pointed to Vera, and Vera’s posts contained a payload that could be decoded locally. In an exposure assessment, I would document that chain as one finding so the owner can see how someone starting from a public asset could discover the associated account and its content.
