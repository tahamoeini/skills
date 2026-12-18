#!/usr/bin/env python3
"""Build per-skill ZIP files and SHA-256 manifest from reviewed local packages."""
import argparse,hashlib,json,zipfile
from pathlib import Path
from install_skill import hashes,SKILLS,ROOT

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    expected=json.loads((SKILLS/"CHECKSUMS.json").read_text(encoding="utf-8"))["packages"]
    args.output.mkdir(parents=True,exist_ok=False)
    archive_hashes={}
    for id,files in expected.items():
        folder=SKILLS/id
        if hashes(folder)!=files: raise ValueError(f"checksum drift: {id}")
        out=args.output/(id+".zip")
        with zipfile.ZipFile(out,"x",compression=zipfile.ZIP_DEFLATED) as z:
            for rel in files:z.write(folder/rel,id+"/"+rel)
            z.write(ROOT/"LICENSE","LICENSE")
        archive_hashes[out.name]=hashlib.sha256(out.read_bytes()).hexdigest()
    (args.output/"SHA256SUMS.json").write_text(json.dumps(archive_hashes,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":main()
