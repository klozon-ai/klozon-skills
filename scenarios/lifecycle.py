"""Contract 3 acceptance in a disposable site. Output contains no raw credentials."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

def exercise(binary, root, report):
    site = root / "trial"
    env = {k:v for k,v in os.environ.items() if not k.startswith(("KLZ_", "KLOZON_", "SHOP_"))}

    def invoke(*args, identity=env, reject=False):
        report["calls"] += 1
        p = subprocess.run([binary,*args,"--format","json"],cwd=site if site.exists() else root,
                           env=identity,text=True,capture_output=True,timeout=90)
        obj=json.loads(p.stdout)
        if bool(p.returncode)!=reject or obj["ok"]==reject:
            raise ValueError("unexpected result for " + " ".join(args[:2]))
        if reject:
            report["expectedDenials"]+=1
        return obj["data"]

    features=invoke("version")["features"]
    assert all(features.get(key)==1 for key in ("recovery","handoff","services"))
    ops={item["path"] for item in invoke("help")["operations"]}
    assert {"new","doctor","change check","status","deploy archive"} <= ops
    invoke("new","trial","--headless","--git=false")
    assert invoke("doctor")["ready"]
    assert invoke("change","plan","--gate")["gatePassed"]
    report["checks"].append("workspace")
    invoke("module","init","sample")
    (site/"workflows").mkdir()
    flow=site/"workflows/sample.yaml"
    flow.write_text("""schemaVersion: 1
name: sample
agent: runner
budget: 2
inputs:
  active: {type: boolean, default: true}
steps:
  - id: probe
    run: sample.echo
    when: {ref: input.active, op: eq, value: true}
    params: {value: trial}
""")
    invoke("check","--profile","release")
    creds=invoke("agent","register","--name","runner","--role","reader","--sites","trial",
                 "--types","page","--emit-token","--ttl","10m")
    runner=dict(env,KLZ_AGENT="runner",KLZ_TOKEN=creds["token"]["token"],KLZ_AUTOMATION_POLL_INTERVAL="1s")
    for perm in ("workflow:run","workflow:read"):
        invoke("agent","grant","--name","runner","--perm",perm)
    invoke("deploy","backup","--operations","--out",root/"not-allowed",identity=runner,reject=True)
    assert not (root/"not-allowed").exists()
    def handoff(reject=True):
        return invoke("doctor","--intent","handoff",identity=runner,reject=reject)
    assert any(i["code"]=="FIRST_DELIVERY_PENDING" for i in handoff()["issues"])
    job=invoke("workflow","run","sample","--key","skip","-p","active=false",identity=runner)
    assert invoke("runs","work","--once",identity=runner)[job["id"]]=="done"
    assert handoff()["deliveries"][0]["evidence"]=="unverified"
    report["checks"].append("no_false_success")
    invoke("workflow","run","sample","--key","real",identity=runner)
    worker=subprocess.Popen([binary,"runs","work"],env=runner,cwd=site,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(80):
            time.sleep(.15)
            if invoke("status",identity=runner)["polls"].get("continuous"):
                break
        accepted=handoff(False)
        assert accepted["ready"] and accepted["deliveries"][0]["evidence"]=="completed"
        report["checks"].append("verified_delivery")
        report["firstDeliverySeconds"]=round(time.monotonic()-report["start"],2)
        flow.write_text(flow.read_text().replace("value: trial","value: changed"))
        assert not handoff()["ready"]
        report["checks"].append("drift_invalidates_evidence")
        invoke("agent","suspend","--name","runner","--reason","test")
        invoke("status",identity=runner,reject=True)
        report["checks"].append("suspension")
    finally:
        worker.terminate()
        worker.wait(timeout=15)
    report["ok"]=True

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--klz",default="klz")
    args=p.parse_args()
    report=dict(ok=False,calls=0,expectedDenials=0,checks=[],start=time.monotonic())
    try:
        with tempfile.TemporaryDirectory() as temp:
            exercise(str(Path(shutil.which(args.klz)).resolve()),Path(temp),report)
    finally:
        report["elapsedSeconds"]=round(time.monotonic()-report.pop("start"),2)
        print(json.dumps(report))
