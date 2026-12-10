import re
 
data = open("image.jpg", "rb").read()
hexstr = re.search(rb"[0-9a-f]{200,}", data).group()
open("key.pem", "wb").write(bytes.fromhex(hexstr.decode()))