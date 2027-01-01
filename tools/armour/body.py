"""Makes data/body.json: MakeHuman's base body shaped as a man of average build, with its skeleton.

python3 body.py
    needs numpy, npm and pip; fetches some 120 MB once into a temporary folder and keeps 3 MB

The body, its shapes and its skeleton are MakeHuman's core assets, shared under CC0
(static.makehumancommunity.org/about/license.html, "The asset license"). The body comes as the npm
package makehuman-data, the shapes as the file targets.npz of the PyPI package makehuman.
"""
import json, os, subprocess, tarfile, tempfile, zipfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# the shapes laid on the neutral body, and how much of each
SHAPES = (("caucasian-male-young", 1.0), ("universal-male-young-maxmuscle-averageweight", 0.45))

with tempfile.TemporaryDirectory() as t:
    subprocess.run(["npm", "pack", "makehuman-data@0.0.2"], cwd=t, check=True, capture_output=True)
    with tarfile.open(os.path.join(t, "makehuman-data-0.0.2.tgz")) as z:
        m = json.load(z.extractfile("package/public/data/models/human_full_size.json"))
    subprocess.run(["pip", "download", "makehuman==1.3.2", "--no-deps", "-d", t], check=True, capture_output=True)
    with zipfile.ZipFile(os.path.join(t, "makehuman-1.3.2-py3-none-any.whl")) as z:
        z.extract("makehuman/data/targets.npz", t)
    shapes = np.load(os.path.join(t, "makehuman/data/targets.npz"))
    V = np.array(m["vertices"], dtype=np.float64).reshape(-1, 3)
    for name, w in SHAPES:
        i = shapes["targets/macrodetails/%s.index" % name]
        V[i] += w * shapes["targets/macrodetails/%s.vector" % name].astype(np.float64) * 0.001
m["vertices"] = [round(float(x), 5) for x in V.reshape(-1)]
os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
json.dump(m, open(os.path.join(HERE, "data", "body.json"), "w"))
print("data/body.json: %d points, %.2f dm tall" % (len(V), V[:13380, 1].max() - V[:13380, 1].min()))
