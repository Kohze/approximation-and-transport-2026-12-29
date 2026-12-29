"""Read back the final archive in an isolated folder and exercise portable checks."""
from pathlib import Path
import tempfile,hashlib,zipfile,sys,json,subprocess,os
root=Path(__file__).resolve().parents[1]
def sha(data):
    return hashlib.sha256(data).hexdigest()
archive=root/"packages"/"Review.zip"
if not __debug__: raise SystemExit("Run without optimization flags")
assert sha(archive.read_bytes())==archive.with_suffix(".zip.sha256").read_text().split()[0]
(root/"build").mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=root/"build",prefix="unpack_") as name:
    work=Path(name)
    with zipfile.ZipFile(archive) as z:
        members=z.namelist()
        assert len(set(members))==len(members)
        for f in members:
            assert (work/f).resolve().is_relative_to(work.resolve())
        z.extractall(work)
    listed=set()
    for line in (work/"CONTENTS.sha256").read_text().splitlines():
        h,f=line.split("  ",1)
        assert f not in listed and f in members
        listed.add(f)
        assert sha((work/f).read_bytes())==h==sha((root/f).read_bytes()),f
    assert listed|{"CONTENTS.sha256"}==set(members)
    print(len(listed),"files agree with both manifest and collection.",flush=True)
    records=json.loads((work/'checks/finite-rerun.json').read_text())
    for i,r in enumerate(records,1):
        script=r['job'].split()[0]
        assert sha((work/script).read_bytes())==r['sha256']
        assert r["exit"]==0 and (work/'checks'/'finite'/('%02d.log'%i)).stat().st_size==r['size']
    print(len(records),"recorded commands matched to script hashes and log sizes.",flush=True)
    for job in ['verify_evidence.py','checks/replay_all.py','check_outputs.py',
                '05-Dilations/verify_period.py','09-Counts/profile_data.py',
                '11-Graph/verify_gap.py','13-Frequencies/law_bounds.py',
                '14-Accuracy/check_accuracy.py','07-Orbits/check_tetralattice.py',
                '02-Fourier/check_progressions.py']:
        result=subprocess.run([sys.executable,'-B',job],cwd=work,encoding="utf-8",
            stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=dict(os.environ,PYTHONUTF8='1'))
        if result.returncode: print(result.stdout);result.check_returncode()
        print(job,result.stdout.strip().splitlines()[-1][:160],flush=True)
print("Archive checks passed.")
