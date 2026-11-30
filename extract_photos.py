# Extracts full-size photos from the original page (index.html.part-*) into _site/img/NN.jpg
import base64, glob, os, re
src = b"".join(open(p, "rb").read() for p in sorted(glob.glob("index.html.part-*"))).decode("utf-8")
os.makedirs("_site/img", exist_ok=True)
imgs = re.findall(r'<img src="data:image/jpeg;base64,([^"]+)"', src)
for i, b in enumerate(imgs, 1):
    open(f"_site/img/{i:02d}.jpg", "wb").write(base64.b64decode(b))
print("photos:", len(imgs))
assert len(imgs) == 37
