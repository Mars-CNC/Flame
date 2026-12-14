# Forensics Git 0

> **Description**: Can you find the flag in this disk image?

## Overview

| Property | Detail |
| --- | --- |
| CTF | CyLab |
| Category | Digital Forensics |
| Difficulty | Medium |
| Files | [disk_image](https://challenge-files.cylabacademy.net/library/196e14a6a341661d834481bd0dc0c3cd353048d481c003e83b3e62acd05146dc/disk.img.gz) |
| Flag Format | academy{...} |

## Solution
 
### 1. Identifying the partitions
 
```bash
gunzip -k disk.img.gz
mmls disk.img
```
 
```
     Slot      Start        End          Length       Description
000:  Meta      0000000000   0000000000   0000000001   Primary Table (#0)
001:  -------   0000000000   0000002047   0000002048   Unallocated
002:  000:000   0000002048   0000616447   0000614400   Linux (0x83)
003:  000:001   0000616448   0001140735   0000524288   Linux Swap / Solaris x86 (0x82)
004:  000:002   0001140736   0002097151   0000956416   Linux (0x83)
```
 
Three partitions: a small Linux partition, a swap partition, and a larger Linux partition likely holding the root filesystem.

![](./img1.png)

### 2. Mounting the larger partition
 
Rather than reconstruct files inode by inode, it's simpler to mount the partition directly and browse it like a normal filesystem. The offset for `mount` is the partition's start sector times the sector size (512 bytes):
 
```bash
mkdir -p /tmp/disk
sudo losetup -f                                  # find a free loop device, e.g. /dev/loop4
sudo losetup -o $((1140736 * 512 - 512)) /dev/loop4 disk.img
sudo mount -t ext4 -o ro /dev/loop4 /tmp/disk
```
 
**Note:** the arithmetic offset (`1140736 * 512`) was off by one sector; the correct offset was `584056832`, one sector (512 bytes) earlier. Worth double-checking the mounted filesystem's UUID against `fsstat`'s output to confirm the right partition and offset.

![](./img2.png)

### 3. Find the git repository
 
```bash
sudo find /tmp/disk -iname ".git" -type d 2>/dev/null
```
 
This revealed a repo at `/tmp/disk/home/ctf-player/Code/secrets`.
 
### 4. Inspect the repo and its history
 
```bash
cd /tmp/disk/home/ctf-player/Code/secrets
cat note.txt
git --no-pager log --all -p
```
 
`note.txt` only held a hint about the flag format:
 
> The CyLab Academy flag format is 'academy{}' where there is some leetspeak phrase in between the curly braces
 
The repository had a single commit, and its **commit message** carried the actual phrase:
 
```
commit 3ced9d485766883f3e3d3526f43418b7e6468e1a (HEAD -> master)
Author: ctf-player <ctf-player@example.com>
Date:   Wed Nov 19 08:49:27 2025 +0000
 
    Wrap this phrase in the flag format: g17_1n_7h3_d15k_041217d8
```
 
![](./img3.png)
 
## Flag
 
`academy{g17_1n_7h3_d15k_041217d8}`

## Tools

`mmls`, `losetup`, `mount`, `git`

## Lessons Learned

- Check whether you submit the flag into the correct challenge or not.