"""Render proyecto.json with the same canvas composition, encode with FFmpeg."""
import os, json, math, base64, subprocess, urllib.request, time, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

root = os.environ["WORKER_URL"].rstrip("/")
token = os.environ["WORKER_TOKEN"]
job = os.environ["ENVIO"]
if not token:
    raise SystemExit("Configure LINK_VIDEO_RENDER_TOKEN in GitHub Actions secrets.")
def api(path, data=None, binary=False):
    body = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(root+path, data=body, headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=120) as r:
        return r.read() if binary else json.load(r)
def callback(state, **fields):
    return api("/api/envios/"+job+"/render",{"estado":state,**fields})
callback("renderizando", run_id=os.environ.get("GITHUB_RUN_ID",""))
# Read the project as a self-contained contract; retry for KV replication.
for n in range(6):
    try:
        contract=api("/api/envios/"+job+"/proyecto")
        break
    except Exception:
        if n==5: raise
        time.sleep(12)
p=contract["proyecto"]
configs=contract["configs"]
Path("proyecto.json").write_text(json.dumps(p,ensure_ascii=False))
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    page=browser.new_page()
    page.goto(Path("motor.html").resolve().as_uri())
    duration=page.evaluate("""async p=>{P=normalize(p);ensurePlan();window.renderImages=await prepareImages();return total()}""",p)
    if not .1 <= duration <= 600: raise ValueError("Duración fuera del rango 0.1–600 segundos")
    audio=None
    if p["voice"]["mode"]=="audio" and p["voice"].get("audio"):
        audio=Path(tmp)/"audio"
        audio.write_bytes(base64.b64decode(p["voice"]["audio"]["data"].split(",",1)[1]))
    outputs=[]
    for i,cfg in enumerate(configs):
        w,h=page.evaluate("c=>dimensions(c.ratio,c.res)",cfg)
        fps=int(cfg["fps"]); count=math.ceil(duration*fps)
        page.evaluate("""([w,h])=>{window.rc=document.createElement('canvas');rc.width=w;rc.height=h}""",[w,h])
        out=Path(tmp)/f"video-{i}.mp4"; cover=Path(tmp)/f"cover-{i}.png"
        cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-f","image2pipe","-vcodec","png","-r",str(fps),"-i","pipe:0"]
        if audio: cmd+=["-i",str(audio),"-af","volume="+str(float(p["voice"]["gain"])/100),"-c:a","aac","-t",str(duration)]
        cmd+=["-c:v","libx264","-preset","fast","-crf","22","-pix_fmt","yuv420p","-movflags","+faststart",str(out)]
        proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        try:
            for f in range(count):
                image=page.evaluate("t=>{paint(rc,t,renderImages);return rc.toDataURL('image/png').split(',')[1]}", f/fps)
                frame=base64.b64decode(image)
                if not f: cover.write_bytes(frame)
                proc.stdin.write(frame)
            proc.stdin.close()
            if proc.wait()!=0: raise RuntimeError("ffmpeg falló")
        finally:
            if proc.poll() is None: proc.kill()
        info={"config":cfg,"w":w,"h":h,"duration":duration,"size":out.stat().st_size,"drawnFps":fps,"ext":"mp4"}
        for kind,path in [("video",out),("cover",cover)]:
            if path.stat().st_size>18*1024*1024: raise ValueError("Resultado supera 18 MiB; reduce resolución o duración.")
            r=api("/api/envios/"+job+"/resultado",{"nombre":path.name,"tipo":"video/mp4" if kind=="video" else "image/png","base64":base64.b64encode(path.read_bytes()).decode()})
            info[kind]=r["id"]
        outputs.append(info)
    browser.close()
    callback("listo",resultados=outputs)
