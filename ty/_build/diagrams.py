import math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, FancyBboxPatch, Polygon, Arc
from matplotlib import font_manager as fm
import numpy as np

FD = "/home/claude/tybuild/fonts/"
for f in ["SS3-Reg.ttf","SS3-Bold.ttf","SS3-Semi.ttf"]:
    fm.fontManager.addfont(FD+f)
plt.rcParams["font.family"] = "Source Sans 3"
GREEN="#173a24"; GOLD="#d9b44a"; RED="#9b1c24"; INK="#1d2a20"; MUTED="#5c6a5f"; CREAM="#f7f5ee"; LINE="#cfc9b6"
OUT="/home/claude/tybuild/img/"; os.makedirs(OUT, exist_ok=True)

def save(fig, name):
    fig.savefig(OUT+name+".png", dpi=200, bbox_inches="tight", facecolor="white", pad_inches=0.08)
    plt.close(fig)

def marker(ax, x, y, n):
    ax.add_patch(Polygon([[x-1.1,y-0.8],[x+1.1,y-0.8],[x,y+1.1]], closed=True, fc=GOLD, ec=INK, lw=1.2, zorder=6))
    ax.text(x, y-0.15, str(n), ha="center", va="center", fontsize=10, weight="bold", color=INK, zorder=7)

def drop(ax, x, y, ang_deg, L=1.0, W=0.55, col=RED, z=5):
    # elongated drop, tail pointing in direction ang
    t = math.radians(ang_deg)
    e = Ellipse((x, y), L, W, angle=ang_deg, fc=col, ec="none", zorder=z); ax.add_patch(e)
    tx, ty = x + math.cos(t)*L*0.85, y + math.sin(t)*L*0.85
    ax.add_patch(Polygon([[x+math.cos(t+1.5)*W*0.25, y+math.sin(t+1.5)*W*0.25],[tx,ty],[x+math.cos(t-1.5)*W*0.25, y+math.sin(t-1.5)*W*0.25]], fc=col, ec="none", zorder=z))

def scene_map():
    fig, ax = plt.subplots(figsize=(8, 5.2)); ax.set_xlim(0, 40); ax.set_ylim(0, 26); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((1,1), 38, 23, fc="#fbfaf5", ec=INK, lw=2.5))
    ax.text(20, 25, "School hall, Ballyfios Community School (not to scale)", ha="center", fontsize=11, weight="bold", color=GREEN)
    # stage
    ax.add_patch(Rectangle((1,19), 38, 5, fc="#ece7d8", ec=INK, lw=1)); ax.text(20, 22.4, "STAGE", ha="center", fontsize=10, color=MUTED, weight="bold")
    # trophy cabinet
    ax.add_patch(Rectangle((15,16.2), 8, 2.2, fc="#dfe9f2", ec=INK, lw=1.5)); ax.text(19, 17.25, "Trophy cabinet\n(glass smashed)", ha="center", va="center", fontsize=8.5)
    for gx,gy in [(16,15.6),(17.4,15.2),(18.6,15.7),(20.5,15.3),(21.6,15.8)]:
        ax.add_patch(Polygon([[gx,gy],[gx+0.5,gy+0.25],[gx+0.2,gy-0.3]], fc="#9fc3e0", ec="#5d84a6", lw=0.6))
    marker(ax, 23.9, 17.2, 1); marker(ax, 14.1, 17.2, 3)
    # note
    ax.add_patch(Rectangle((17.2,12.4), 2.2, 1.4, fc="white", ec=INK, lw=1, angle=8)); ax.text(18.3,13.1,"note", fontsize=7.5, ha="center", rotation=8)
    marker(ax, 16.2, 12.6, 2)
    # volcano display & powder
    ax.add_patch(Rectangle((27,12), 6, 3, fc="#f1e5c7", ec=INK, lw=1.2)); ax.text(30, 13.5, "Volcano display\n(baking soda)", ha="center", va="center", fontsize=8.5)
    ax.add_patch(Ellipse((28.5, 9.6), 6, 2.6, fc="#f3f3f3", ec="#bbbbbb", lw=1));
    ax.add_patch(Ellipse((28.9, 9.6), 2.0, 0.95, fc="#bdbdbd", ec="#888", lw=0.8)); ax.add_patch(Ellipse((27.4, 9.6), 1.0, 0.75, fc="#bdbdbd", ec="#888", lw=0.8))
    ax.text(28.4, 7.6, "shoe print in powder", fontsize=7.5, ha="center", color=MUTED)
    marker(ax, 32.2, 9.4, 5); marker(ax, 27.0, 6.6, 6)
    # blood trail from cabinet towards fire exit (right side, y~6)
    pts = [(22.5,14.3),(24.2,12.6),(26,11.2),(28.5,10.8),(31,9.8),(33.5,8.4),(35.6,7.4)]
    for i,(x,y) in enumerate(pts[:-1]):
        nx,ny = pts[i+1]; ang = math.degrees(math.atan2(ny-y, nx-x)); drop(ax, x, y, ang, L=0.9, W=0.45)
    marker(ax, 23.6, 11.0, 4)
    # doors
    ax.add_patch(Rectangle((38.6, 5.0), 0.8, 4, fc=RED, ec="none")); ax.text(36.2, 4.0, "FIRE EXIT", fontsize=9, weight="bold", color=RED, ha="center")
    ax.add_patch(Rectangle((8, 0.6), 5, 0.8, fc=GREEN, ec="none")); ax.text(10.5, 2.1, "Main door", fontsize=9, weight="bold", color=GREEN, ha="center")
    ax.add_patch(Rectangle((0.6, 9), 0.8, 4, fc="#8a6d12", ec="none")); ax.text(3.6, 8.1, "Side door\nto canteen", fontsize=8.5, color="#8a6d12", ha="center", weight="bold")
    # legend
    ax.add_patch(Polygon([[2.2,4.7],[3.8,4.7],[3,6.1]], fc=GOLD, ec=INK)); ax.text(4.3, 5.2, "Evidence marker", fontsize=8.5, va="center")
    drop(ax, 3.0, 3.4, 0, L=0.9, W=0.45); ax.text(4.3, 3.4, "Blood drop", fontsize=8.5, va="center")
    save(fig, "scene_map")

def fp(ax, kind, cx=0, cy=0, s=1.0, col=INK):
    ax.add_patch(Ellipse((cx,cy), 2.2*s, 2.9*s, fc="#fbf7ee", ec=MUTED, lw=1))
    clip = Ellipse((cx,cy), 2.2*s, 2.9*s, transform=ax.transData)
    lines=[]
    if kind=="arch":
        for k in range(-7,8):
            x=np.linspace(-1.2,1.2,80); y=0.18*k+0.45*np.exp(-(x/0.55)**2)*(1-abs(k)/9)
            lines.append((cx+x*s, cy+y*s))
    elif kind=="loop":
        for r in np.arange(0.12,1.0,0.13):
            th=np.linspace(-math.pi/2, math.pi/2, 60)
            x=-0.2+r*np.cos(th); y=0.1+r*np.sin(th)
            x=np.concatenate([[-1.3],x,[-1.3]]); y=np.concatenate([[0.1-r],y,[0.1+r]])
            lines.append((cx+x*s, cy+y*s))
        for k in range(-6,7):
            if abs(k)<=7:
                x=np.linspace(-1.2,1.2,60); y=0.2*k*np.ones_like(x)+0.05*np.sin(x*3)
                if abs(0.2*k-0.1)>1.0: lines.append((cx+x*s, cy+y*s))
    else:
        th=np.linspace(0, 9*math.pi, 900); r=0.04+0.035*th
        lines.append((cx+r*np.cos(th)*s, cy+(r*np.sin(th)*1.15)*s))
    for x,y in lines:
        l,=ax.plot(x,y,color=col,lw=1.3*s); l.set_clip_path(clip)

def fp_patterns():
    fig, axs = plt.subplots(1,3, figsize=(7.5,3.1))
    for ax,k,lab in zip(axs,["arch","loop","whorl"],["Arch","Loop","Whorl"]):
        ax.set_xlim(-1.4,1.4); ax.set_ylim(-1.9,1.6); ax.set_aspect("equal"); ax.axis("off")
        fp(ax,k); ax.text(0,-1.75,lab,ha="center",fontsize=14,weight="bold",color=GREEN)
    save(fig,"fp_patterns")

def fp_suspects():
    fig, axs = plt.subplots(1,5, figsize=(9.5,2.9))
    data=[("Scene print","whorl",RED),("A: Doyle","loop",INK),("B: Nolan","arch",INK),("C: Fahy","whorl",INK),("D: Walsh","whorl",INK)]
    for ax,(lab,k,c) in zip(axs,data):
        ax.set_xlim(-1.4,1.4); ax.set_ylim(-1.95,1.6); ax.set_aspect("equal"); ax.axis("off")
        fp(ax,k,col=c); ax.text(0,-1.8,lab,ha="center",fontsize=12,weight="bold",color=RED if c==RED else GREEN)
    save(fig,"fp_suspects")

def chroma_setup():
    fig, ax = plt.subplots(figsize=(4.6,4.4)); ax.set_xlim(0,10); ax.set_ylim(0,11); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([1,9],[10,10],color=MUTED,lw=3); ax.text(5,10.4,"pencil or rod",ha="center",fontsize=9,color=MUTED)
    ax.add_patch(Rectangle((2,1),6,7.5,fc="none",ec=INK,lw=2))
    ax.add_patch(Rectangle((2.05,1.05),5.9,1.3,fc="#cfe6f5",ec="none"))
    ax.add_patch(Rectangle((4.2,1.5),1.6,8.5,fc="white",ec=INK,lw=1.2))
    ax.plot([4.2,5.8],[3.0,3.0],color="#555",lw=1,ls="--")
    for y,c in [(3.0,"#222"),(5.0,"#2b5fb0"),(6.2,"#7c3aa8"),(7.3,"#d6a400")]:
        ax.add_patch(Ellipse((5,y),0.7,0.45,fc=c,ec="none",alpha=0.85))
    ax.plot([4.2,5.8],[8.3,8.3],color=RED,lw=1.2)
    for txt,y,x2 in [("solvent front",8.3,5.8),("dyes separate",6.2,5.4),("start line (pencil)",3.0,5.8),("water (solvent)",1.7,7.9)]:
        ax.annotate(txt,(x2,y),(8.4,y+0.15),fontsize=9,va="center",arrowprops=dict(arrowstyle="-",color=MUTED,lw=0.8))
    save(fig,"chroma_setup")

def fibres():
    fig, axs = plt.subplots(1,3, figsize=(7.8,3.0))
    for ax,lab in zip(axs,["Wool: scales","Cotton: twisted ribbon","Polyester: smooth rod"]):
        ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.35,1.2); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Circle((0,0),1.08,fc="#fbfaf5",ec=INK,lw=1.5))
        ax.text(0,-1.3,lab,ha="center",fontsize=12,weight="bold",color=GREEN)
    a=axs[0]; a.add_patch(Rectangle((-0.22,-1.0),0.44,2.0,fc="#c9b48f",ec="#7b6340",lw=1))
    for y in np.arange(-0.95,1.0,0.16):
        a.add_patch(Arc((0,y),0.44,0.18,theta1=180,theta2=360,color="#6b522f",lw=1.1))
    a=axs[1]; y=np.linspace(-1.0,1.0,200); w=0.2*(0.55+0.45*np.abs(np.cos(y*4.5)))
    a.fill_betweenx(y,-w,w,color="#eef0ee",ec="#777",lw=1)
    for yy in np.arange(-0.9,1.0,0.35): a.plot([-0.16,0.16],[yy,yy+0.12],color="#999",lw=0.8)
    a=axs[2]; a.add_patch(Rectangle((-0.13,-1.0),0.26,2.0,fc="#dfe6f1",ec="#5a6d8a",lw=1)); a.plot([0.04,0.04],[-1,1],color="white",lw=1.6)
    save(fig,"fibres")

def drop_shapes():
    fig, ax = plt.subplots(figsize=(7,2.6)); ax.set_xlim(0,14); ax.set_ylim(0,5); ax.set_aspect("equal"); ax.axis("off")
    for x,L,W,lab in [(2,1.4,1.4,"90°: round"),(6.5,1.9,1.15,"60°: oval"),(11,2.8,0.95,"30°: long, with tail")]:
        if L==W: ax.add_patch(Circle((x,2.8),0.7,fc=RED,ec="none"))
        else: drop(ax,x,2.8,0,L=L,W=W)
        ax.text(x+0.3,0.9,lab,ha="center",fontsize=12,weight="bold",color=GREEN)
    ax.annotate("",xy=(13.6,4.4),xytext=(9.6,4.4),arrowprops=dict(arrowstyle="->",color=INK,lw=1.6))
    ax.text(11.6,4.65,"direction of travel",ha="center",fontsize=10,color=INK)
    save(fig,"drop_shapes")

def trail():
    fig, ax = plt.subplots(figsize=(7.5,2.4)); ax.set_xlim(0,16); ax.set_ylim(0,5); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0.3,1.4),1.6,2.4,fc="#dfe9f2",ec=INK)); ax.text(1.1,0.9,"cabinet",ha="center",fontsize=10)
    ax.add_patch(Rectangle((15.2,1.2),0.5,2.8,fc=RED,ec="none")); ax.text(15.4,0.7,"fire exit",ha="center",fontsize=10,color=RED,weight="bold")
    for i,x in enumerate(np.arange(3,14.5,1.6)):
        drop(ax,x,2.6+0.25*math.sin(i),0,L=0.95,W=0.48)
    save(fig,"trail")

def dna_profile():
    fig, ax = plt.subplots(figsize=(7.2,4.3)); ax.set_xlim(0,11); ax.set_ylim(-0.6,10.4); ax.axis("off")
    lanes=[("Scene\nblood",[9.1,8.0,6.4,5.2,3.3,1.5]),("A",[9.1,7.3,6.0,4.6,3.3,2.2]),("B",[8.6,8.0,6.8,5.2,2.8,1.1]),("C",[9.1,8.0,6.4,5.2,3.3,1.5]),("D",[9.4,7.6,6.4,4.2,3.0,1.8])]
    ax.add_patch(Rectangle((0.3,0.6),10.4,9.6,fc="#14202b",ec="none"))
    for i,(lab,bands) in enumerate(lanes):
        x=1.3+i*2.05
        ax.add_patch(Rectangle((x-0.6,0.8),1.2,9.2,fc="#1d2c3a",ec="none"))
        for b in bands: ax.add_patch(Rectangle((x-0.55,b-0.12),1.1,0.24,fc="#ffd166" if i==0 else "#7fe0d0",ec="none"))
        ax.text(x,-0.35,lab,ha="center",va="center",fontsize=11,weight="bold",color=RED if i==0 else GREEN)
    save(fig,"dna_profile")

for f in [scene_map,fp_patterns,fp_suspects,chroma_setup,fibres,drop_shapes,trail,dna_profile]: f()
print(sorted(os.listdir(OUT)))
