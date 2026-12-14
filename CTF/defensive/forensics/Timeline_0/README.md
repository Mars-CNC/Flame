# Timeline 0

> **Description**: Can you find the flag in this disk image? Wrap what you find in the academy{} flag format.

## Overview

| Property | Detail |
| --- | --- |
| CTF | CyLab |
| Category | Digital Forensics |
| Difficulty | Medium |
| Files | [disk_image](https://challenge-files.cylabacademy.net/library/bf9a20c350075c5863371e078daee1d570d4062902edc8a4a042e02a7cebf161/partition4.img.gz) |
| Files Format | academy{...} |

## Analyze

The file's name is called "Timeline", it probably has something to do about time-based events.

## Solution

### Identifying the image

So they gave me the `.img.gz` file, unzipping it would be my first move.

```console
gunzip -k partition4.img.gz
```

I'll check the file system real quick:

![](./img1.png)

Interesting... so it's a single Ext4 filesystem with no partition table.

### Building a timeline

I'm going to use the Sleuth Kit for this one, I have to see the metadata along with its sorted timeline:

```console
fls -r -m / partition4.img > body.txt
mactime -b body.txt -d -y > timeline.csv
head -40 timeline.csv
```

Time to hunt files again.

### Spotting unusual files

So I quickly spotted an unusual file at the starting point, `/bin/bcab` (inode 4945). Why you ask?

- Its date differs a huge gap between the other files
- It's only 41 bytes
- It was oddly created at 1985-01-01 17:00:00 UTC

![](./img2.png)

### Reading and decoding the file

```bash
icat partition4.img 4945
```

Output:
`NzFtMzExbjNfMHU3MTEzcl9oM3JfNDNhMmU3YWYK`

Seems like a base64 string to me, I'll just decode it manually:

![](./img3.png)

## Flag

`academy{71m311n3_0u7113r_h3r_43a2e7af}`

## Lessons Learned

- Don't create a file with an obvious spot within the metadata.

## Tools

The Sleuth Kit (`fsstat`, `fls`, `mactime`, `icat`) and `base64`.
