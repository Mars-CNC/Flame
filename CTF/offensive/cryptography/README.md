# StegoRSA

> **Description**: A message has been encrypted using RSA. The public key is gone… but someone might have been careless with the private key. Can you recover it and decrypt the message?

## Overview

| Property | Detail |
| --- | --- |
| CTF | CyLab |
| Category | Cryptography |
| Difficulty | Easy |
| Files | [flag](https://challenge-files.cylabacademy.net/library/9158482a92a4408128c3c320458089d0e8c2c1d8d8120ddaaabdf90397e4cedb/flag.enc) [image](https://challenge-files.cylabacademy.net/library/9158482a92a4408128c3c320458089d0e8c2c1d8d8120ddaaabdf90397e4cedb/image.jpg) |
| Flag Format | academy{...} |

## Analysis

`flag.enc` is exactly 256 bytes.The message should be a single RSA ciphertext, I need to get the matching private key for decryption. I decided to check the `image.jpg` file, a key photo... the key itself might be hidden inside it.

![](./image.jpg)

I tried running `file` on the `image.jpg` file, and I got this result:

```console
$ file image.jpg
image.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, comment: "2d2d2d2d2d424547494e2050524956415445204b45592d2d2d2d2d0a4d494945767749424144414e42676b71686b6947397730424151454641415343424b6b"
```

The comment seems like a hex string, I'll try converting it using CyberChef:

![](./image1.png)

A start of a PEM file, hm...

## Solution

### 1. Extract and decode the hidden key

The comment is stored as plain text in the JPEG, so 'strings' should also finds it. I'll try pulling the hex string with a regex and decoded it:

```python
import re
 
data = open("image.jpg", "rb").read()
hexstr = re.search(rb"[0-9a-f]{200,}", data).group()
open("key.pem", "wb").write(bytes.fromhex(hexstr.decode()))
```

I opened the `key.pem` file, and I got this private key:
```console
-----BEGIN PRIVATE KEY-----
MIIEvwIBADANBgkqhkiG9w0BAQEFAASCBKkwggSlAgEAAoIBAQDlt8qdIgi0wFkW
1vmDlfo5TxLUINL6cOGNSf0rQgOwCLBowmbKUvB+LhRXeaf5WrDe5u82TqiSaynV
8w2UQAShCOIHkG9Y8OI7GyTFdjRR/V1jDgmWkYrfLqSdjguMmJkMqPEJG0nZPKZQ
InAjB8C6NZjrKqcLxsDM+usulu4Nxj7WarTtxIkhJ/b/yTD4RoD7qb7M6vHaUYuU
hMsK5+mi09Bg80POQRVTWcnLpwZbGN3GP/tQvK2cYrCBG1F/KZOQn6F3nmiyfu6b
unS6pGNz2l+J3ko1YInKTrE3wClpiCBRPSF/KJeB4oWYP5jIVcjYm7gp5GFTjzJD
LBHdxcJLAgMBAAECggEAB1+1h0wEqvQb+kds4CHgnPEv/4oNDfoex/RHxitq4lCO
O2V/1p9bg8g+T30ZqmRLKJf/bTBHe9coyg9eZ1y325t3Y60OYWKA92+aMSR57p2L
KHKNeoZo6xLTXVo4fmaWcx3e5bqCO36nwlR4q1BW97WEu/fHZF9hw9dCHfPhwzbM
UErPLcp72NEmatavKvuyR1Hui/CuUpmqTNteCvvBumxfRC0Yyy+C0KbvU+WwpHp7
q8nAkJ/ZnnyLgDj6Bg/FuANxZv8Elb+wN48ZsimoL9yX5egj9Rc+tTu6sxdVJh4m
KvQxHL7POIFz+n/gttYvDehXd1lUMi3pnJXBciMW4QKBgQD8RhQQsxt3as5dGbwe
cYnw41Yg0FEJoyFofE8QY3JsfjXgZfU3EX5LBSrF97kZHhN7C+ZnqvDHt5KKcQT9
V47N2UPjXMGN+kTCByp7clkDILjId5u6hg6j4wNppwGm2pwpghTT8RkUN+x1pmeP
/5lXN3EJv/9Kzn8FHENBPFToWQKBgQDpHGxDJvP4PhqOC0Ig0mROXQDibTSy7vm4
HjsCPAOa6uyEX/w6Y4INJS/0xrKmf7WBHggbKfhoIVMxROlyjheMVvF1AMUfrSwh
wS8PfBvOJbK+KOO6wI7NVWMjjL3sqz03y9huilmS4QSAdg0MLI0jJWUiOu4l+2bY
Qadgg/YrQwKBgQCV7XwdVKTdOs+8SwAfQ7EMRb+5LrUKujWvqDlA7ylgyz1vyIiM
msvpAAAkuY37HIHNXgwnzlLdDv97YaHqgq/vLNGI/WZW38cfXSzlQtcd4cOP+G3H
08Y9pjwv/T4hEMlAbfu83gvelUHlxejEjs5uJBf9CGtL5R9eRSa/TYDUuQKBgQCW
UsPl0frF/JZ3Pv9X1xTkC8mEOlQfh0f12VjIKhdREWmQO62VoZG+FFsGiBOwlu5e
4xTrH3eW/tZ9ESlRvBunXnG6t9JmiO/KnJ9SZwAvQdQwGIIybfYop4WU6S+YrRx/
HK7nKcR1mTGj/XyQezJQlc7P8hyc1bAOiNf8v1xBrQKBgQDddM3r2XsyPNfHy6Bn
UK8JXZsvLHXb90I1Du6eaHCet//3PlTsOoYeCfAKiWioQ5zUGreWUacEqLQ681Sx
vFrGmJ2Zb5chNkdCFaxguTrtLWt5FSHtvAJMENIArD8XHoTtbawp10bvQMSwb3NZ
vfHtq8JnGBthOzePCTabmPTuUw==
-----END PRIVATE KEY-----
```

It's a 2048-bit key, which matches the 256-byte ciphertext.

### 2. Decrypt the message

I tried the common padding modes with `openssl pkeyutl`:

```console
$ openssl pkeyutl -decrypt -inkey key.pem -in flag.enc
```

Giving me the result:
```
academy{rs4_k3y_1n_1mg_3e14722a}
```

## Flag

```
academy{rs4_k3y_1n_1mg_3e14722a}
```

## Lessons Learned

- Check file metadata before reaching for heavier steganography tools.
- Try every single padding modes.
- Never store private keys in public files, even hidden in an image's metadata.

## Tools

`file`, `strings`, Python 3, OpenSSL.
