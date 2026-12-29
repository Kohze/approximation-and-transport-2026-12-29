"""Run the 28 finite comparison commands. No network or Lean required."""
from pathlib import Path
import sys,hashlib,time,argparse,subprocess,concurrent.futures,os
root=Path(__file__).resolve().parent
jobs=[
  "01-Mixed/check_profiles.py --cases 10000",
  "01-Mixed/check_subsets.py --trials 3000",
  "02-Fourier/check_blocks.py",
  "03-Uniform/check_systems.py --seed 731947 --cases 4000 --rounds 2 4 15 32",
  "03-Uniform/check_systems.py --cases 10000",
  "05-Dilations/check_dilation.py --depth 200",
  "05-Dilations/verify_period.py",
  "04-Normality/check_blocks.py",
  "06-Noise/check_signs.py",
  "06-Noise/check_probe.py",
  "06-Noise/check_ideals.py --limit 100000",
  "07-Orbits/check_orbits.py",
  "07-Orbits/check_geometry.py",
  "08-Rare/check_pairs.py",
  "08-Rare/check_rare.py",
  "09-Counts/check_grids.py --cases 40000",
  "09-Counts/profile_data.py",
  "09-Counts/check_data.py --cases 4000",
  "10-Limits/check_patterns.py",
  "10-Limits/check_labels.py",
  "11-Graph/check_clock.py --trials 10000",
  "11-Graph/gap.py 24,132,100,80,100 24,132,100,50,50 24,132,100,150,150",
  "11-Graph/verify_gap.py",
  "12-Dimension/check_sweeps.py --side 13",
  "12-Dimension/finite_dimension.py",
  "13-Frequencies/check_excursions.py --cases 20000",
  "13-Frequencies/law_bounds.py",
  "02-Fourier/check_progressions.py"
]
def run(item):
    i,job=item
    start=time.monotonic()
    args=job.split()
    env=dict(os.environ,PYTHONUTF8="1",PYTHONDONTWRITEBYTECODE="1",
             OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",OMP_NUM_THREADS="1")
    env.pop("PYTHONOPTIMIZE",None)
    output=out/("%02d.log"%i)
    with output.open("wb") as stream:
        r=subprocess.run([sys.executable,"-B","-u",*args],cwd=root,env=env,stdout=stream,stderr=subprocess.STDOUT)
    t=time.monotonic()-start
    raw=output.read_bytes()
    print(i,"OK" if r.returncode==0 else "FAILED",round(t,1),"s",job,flush=True)
    return dict(job=job,exit=r.returncode,elapsed=round(t,2),size=len(raw),
                sha256=hashlib.sha256((root/args[0]).read_bytes()).hexdigest())

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--workers",type=int,default=1)
    cfg=cli.parse_args()
    out=root/"build"/"finite-recheck"
    out.mkdir(exist_ok=True,parents=True)
    import json,platform,numpy,scipy
    print("python",platform.python_version(),"numpy",numpy.__version__,"scipy",scipy.__version__,flush=True)
    print("commands",len(jobs),"workers",cfg.workers,flush=True)
    with concurrent.futures.ThreadPoolExecutor(cfg.workers) as pool:
        results=list(pool.map(run,enumerate(jobs,1)))
    (out/"results.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
    n=sum(v["exit"]==0 for v in results)
    print("Completed",n,"of",len(jobs),"commands with zero exit",flush=True)
    sys.exit(int(n!=len(jobs)))
