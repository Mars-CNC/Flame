# Timeline 1

> **Description**: Can you find the flag in this disk image? Wrap what you find in the academy{} flag format.

## Overview

| Property | Detail |
| --- | --- |
| CTF | CyLab |
| Category | Digital Forensics |
| Difficulty | Medium
| Files | [disk_image](https://challenge-files.cylabacademy.net/library/0b369ed5974a5e777ca3bc323bd39d75a6f27762a449d16cd2a0ffc08b2a6aa8/timeline-1-partition4.img.gz) |
| Files Format | academy{...} |

## Analyze

The file's name is called "Timeline", it probably has something to do about time-based events.

## Solution

### Identifying the image

So they gave me the `.img.gz` file, unzipping it would be my first move.

```console
gunzip -k timeline-1-partition4.img.gz
```

Results:

![](./img1.png)

I'll check the file system real quick:

![](./img2.png)

Interesting... so it's a single Ext4 filesystem with no partition table.

### Building a timeline

I'm going to use the Sleuth Kit for this one, I have to see the metadata along with its sorted timeline:

```console
fls -r -m / timeline-1-partition4.img > body.txt
mactime -b body.txt -d -y > timeline.csv
tail -60 timeline.csv
```

Time to hunt files again.

### Spotting unusual files

So I spotted an unusual file near the end of the timeline, `/etc/chat` (inode 32716). Why you ask?

- It's not a file I would expect on a standard Alpine system.
- It's only 49 bytes
- It was created on its own at 2025-12-01 21:50:07 UTC

![](./img3.png)

### Reading and decoding the file

```bash
icat timeline-1-partition4.img 32716
```

Output:
`NTczNDE3aDEzcl83aDRuXzdoM18xNDU3XzU4NTI3YmIyMjIK`

Seems like a base64 string to me, I'll just decode it manually:

![](./img4.png)

## Flag

`academy{573417h13r_7h4n_7h3_1457_58527bb222}`

## Lessons Learned

- Because it's a timeline, it narrowed the files down to the few that break the pattern (Making it easier for me to find).

## Tools

The Sleuth Kit (`fsstat`, `fls`, `mactime`, `icat`) and `base64`.
