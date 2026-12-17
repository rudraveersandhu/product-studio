#!/usr/bin/env python3
"""Optional documentation renderer: needs Pillow and FFmpeg, not plugin runtime.
Creates a silent MP4 using actual local CLI output from the fictional example.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/"docs"
DEMO=ROOT/"examples/weekly-planner-demo"
STUDIO="plugins/product-studio/scripts/studio.py"
ECON="plugins/product-studio/scripts/economics.py"
DEMO_REL="examples/weekly-planner-demo"
transcript=[]
def actual(args, expected=0, shown=None):
    p=subprocess.run([sys.executable,*args],cwd=ROOT,text=True,capture_output=True)
    if p.returncode!=expected:
        raise RuntimeError(f"Unexpected return code {p.returncode}: {p.stdout} {p.stderr}")
    output=(p.stdout+p.stderr).strip()
    command=shown or "python3 "+" ".join(args)
    transcript.append(f"$ {command}\n{output}\n[exit={p.returncode}]\n")
    return command,output

cmd,status=actual([STUDIO,"--root",DEMO_REL,"status"])
cmd2,gate=actual([STUDIO,"--root",DEMO_REL,"gate","G4"])
cmd3,check=actual([STUDIO,"--root",DEMO_REL,"check","prd"])
cmd4,raw=actual([ECON,DEMO_REL+"/product-studio-workspace/economics-input.json"])
d=json.loads(raw)
econ_lines=["Scenario       Revenue      Contribution    Operating result"]
for label,case in d["scenarios"].items():
    r=case["outputs"]
    econ_lines.append(f"{label:<14} ${r['gross_monthly_revenue']:>8.2f}    ${r['contribution']:>9.2f}       ${r['operating_result']:>9.2f}")
econ_lines.extend(["","USD / month; scenario inputs are hypothetical.","Values from the actual local calculator output."])
with tempfile.TemporaryDirectory() as tmp:
    copy=Path(tmp)/"demo-copy"
    shutil.copytree(DEMO,copy)
    p=copy/"product-studio-workspace/01-discovery.md"
    p.write_text(p.read_text()+"\nDemo revision: fictional upstream input changed.\n")
    transcript.append("A disposable copy of the demo was edited: 01-discovery.md.\n")
    cmd5,stale=actual([STUDIO,"--root",str(copy),"status"],shown=f"python3 {STUDIO} --root <disposable-copy> status")
    _,blocked=actual([STUDIO,"--root",str(copy),"check","prd"],expected=1,shown=f"python3 {STUDIO} --root <disposable-copy> check prd")
(DOCS/"demo-transcript.txt").write_text("Actual local Python CLI output; fictional example only.\n\n"+"\n".join(transcript),encoding="utf-8")

W,H=1280,720
BG="#101720"; SURF="#18232F"; FG="#F3F6FC"; MUTED="#B6C5D5"; LIME="#A6F6B4"; GOLD="#F8C66A"; BLUE="#8EC7FC"
# Prefer portable system fonts where available.
fontroots=[Path("/usr/share/fonts/truetype/dejavu"),Path("/Library/Fonts"),Path("/System/Library/Fonts")]
def font(name,size):
    for root in fontroots:
        p=root/name
        if p.exists():
            return ImageFont.truetype(str(p),size)
    # Pillow can locate DejaVuSans by name on common Linux environments.
    return ImageFont.truetype(name,size)
sans=lambda size:font("DejaVuSans.ttf",size)
bold=lambda size:font("DejaVuSans-Bold.ttf",size)
mono=lambda size:font("DejaVuSansMono.ttf",size)

def header(im, n, title, sub):
    dr=ImageDraw.Draw(im)
    dr.text((54,36),"PRODUCT STUDIO   /   LOCAL CLI WALKTHROUGH",font=bold(19),fill=LIME)
    dr.text((1100,36),f"{n:02d} / 06",font=mono(19),fill=MUTED)
    dr.text((54,81),title,font=bold(43),fill=FG)
    dr.text((54,142),sub,font=sans(22),fill=MUTED)
    dr.line((54,676,1226,676),fill="#334252",width=2)
    dr.text((54,686),"FICTIONAL DEMO  •  No live Claude session, real customers, or real approvals",font=sans(16),fill=MUTED)
    return dr
def terminal(n,title,sub,command,lines,footer,color=LIME,size=22):
    im=Image.new("RGB",(W,H),BG);dr=header(im,n,title,sub)
    dr.rounded_rectangle((54,190,1226,595),radius=16,fill=SURF,outline="#34495C",width=2)
    dr.text((78,209),"ACTUAL LOCAL COMMAND",font=bold(16),fill=BLUE)
    y=242
    # Use exact output excerpts, wrapping at width without changing content.
    max_chars=82 if size<=22 else 74
    for row in textwrap.wrap("$ "+command,width=92,break_long_words=False,break_on_hyphens=False):
        dr.text((78,y),row,font=mono(19),fill=MUTED);y+=27
    y+=12
    for line in lines:
        parts=textwrap.wrap(line,width=max_chars,break_long_words=False,break_on_hyphens=False) or [""]
        for part in parts:
            if y>566: raise RuntimeError(f"Frame {n} has too much output")
            dr.text((78,y),part,font=mono(size),fill=color if ("conditional" in part or "passed" in part or "stale" in part or "Error:" in part) else FG);y+=29 if size>19 else 25
    for idx,line in enumerate(textwrap.wrap(footer,width=100)):
        dr.text((54,609+27*idx),line,font=sans(21),fill=MUTED)
    return im

title=Image.new("RGB",(W,H),BG); dr=header(title,1,"Plan before you build.","An open-source planning workflow for mobile, SaaS and AI products")
for i,(a,b) in enumerate([("01","Discover"),("02","Design"),("03","Validate"),("04","Handoff")]):
    x=54+i*297
    dr.rounded_rectangle((x,225,x+281,490),radius=22,fill=SURF,outline="#34495C",width=2)
    dr.text((x+23,251),a,font=bold(57),fill=LIME)
    dr.text((x+23,348),b,font=bold(29),fill=FG)
    dr.text((x+23,399),"Human gate",font=sans(21),fill=MUTED)
dr.text((54,550),"10 paired artifacts  •  4 approval gates  •  12 specialist skills",font=bold(27),fill=FG)
dr.text((54,598),"Next: real local commands on the fictional Weekly Planner example.",font=sans(21),fill=MUTED)

status_excerpt=[x for x in status.splitlines() if "Conditions:" not in x]
# Compact display: keep separate stage lines from actual output, grouped into 2 columns
status_frame=Image.new("RGB",(W,H),BG); dr=header(status_frame,2,"Inspect project state","Status shows ten checked stages and four conditional demonstration gates.")
dr.rounded_rectangle((54,190,1226,600),radius=16,fill=SURF,outline="#34495C",width=2)
for j,row in enumerate(textwrap.wrap("$ "+cmd,width=90,break_long_words=False,break_on_hyphens=False)):
    dr.text((78,214+j*26),row,font=mono(19),fill=MUTED)
for i,line in enumerate(status_excerpt[:-1]):
    col=i//7; row=i%7
    dr.text((78+col*560,285+row*37),line.strip(),font=mono(22),fill=GOLD if "conditional" in line else FG)
dr.text((78,559),status_excerpt[-1],font=mono(18),fill=LIME)
dr.text((54,619),"A structural check is not proof of real-world validation.",font=sans(22),fill=MUTED)

gate_lines=gate.splitlines()
# Break lengthy fingerprint legibly; the full command/result is in transcript.
gate_lines=[line for line in gate_lines if not line.startswith("Conditional stages:")]
gate_frame=terminal(3,"Inspect a decision gate","A gate fingerprint identifies the exact reviewed artifact set.",cmd2,gate_lines,"Every demo approval is conditional. A real user must explicitly approve their own gate.",color=GOLD,size=19)
econ_frame=terminal(4,"Calculate revenue scenarios","Low, base and high values are calculated, not predicted.",cmd4,econ_lines,"Sample inputs are invented. The base case illustrates a negative operating result.",color=GOLD,size=19)
stale_lines=stale.splitlines()[:5]+["", "Separate check prd command:", blocked]
stale_frame=terminal(5,"Upstream edit, downstream block","A changed discovery artifact stops later stages in a disposable copy.",cmd5,stale_lines,"Stale planning artifacts must be reviewed and refreshed, then re-approved.",color=GOLD,size=19)
check_frame=terminal(6,"Review the PRD","The original fictional example still passes structural validation.",cmd3,check.splitlines(),"Next: run the live Claude Code smoke test, then validate with real customers.",size=22)

frames=[title,status_frame,gate_frame,econ_frame,stale_frame,check_frame]
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp)
    manifest=[]
    for i,im in enumerate(frames):
        f=tmp/f"frame{i}.png";im.save(f)
        manifest.extend([f"file '{f.as_posix()}'","duration 6"])
    manifest.append(f"file '{(tmp/'frame5.png').as_posix()}'")
    file=tmp/"concat.txt";file.write_text("\n".join(manifest)+"\n")
    subprocess.run(["ffmpeg","-y","-hide_banner","-loglevel","error","-f","concat","-safe","0","-i",str(file),
                    "-r","24","-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart","-crf","21",str(DOCS/"demo.mp4")],check=True)
title.save(DOCS/"demo-cover.png")
print("Saved docs/demo.mp4, demo-cover.png and actual transcript.")
