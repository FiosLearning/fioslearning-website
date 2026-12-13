import math, os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, Polygon, FancyBboxPatch, Wedge, Arc
from matplotlib import font_manager as fm
fm.fontManager.addfont("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf")
OUT="/home/claude/tybuild/art/"; os.makedirs(OUT,exist_ok=True)
Y="#FFD400"; W="#F4F1EA"; R="#E63946"; T="#2EC4B6"; K="#121417"
def canvas(w,h,xl=(0,10),yl=(0,10)):
    fig=plt.figure(figsize=(w,h)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return fig,ax
def save(fig,n): fig.savefig(OUT+n+".png",dpi=200,transparent=True); plt.close(fig)

def tape():
    fig=plt.figure(figsize=(16,1.0)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,16); ax.set_ylim(0,1); ax.axis("off")
    ax.add_patch(Rectangle((0,0),16,1,fc=Y,ec="none"))
    ax.add_patch(Rectangle((0,0.06),16,0.05,fc=K)); ax.add_patch(Rectangle((0,0.89),16,0.05,fc=K))
    x=0.2
    while x<16:
        ax.text(x,0.5,"CRIME SCENE",fontfamily="Anton",fontsize=30,va="center",color=K); x+=3.0
        ax.text(x,0.5,"DO NOT CROSS",fontfamily="Anton",fontsize=30,va="center",color=K); x+=3.4
    save(fig,"tape")

def whorl(n="whorl_bg",col=Y,a=0.10,lw=6):
    fig,ax=canvas(8,8,(-1.2,1.2),(-1.2,1.2))
    th=np.linspace(0,22*math.pi,3000); r=0.02+0.016*th
    ax.plot(r*np.cos(th),r*np.sin(th)*1.2,color=col,lw=lw,alpha=a,solid_capstyle="round")
    save(fig,n)

def line_art(name, draw):
    fig,ax=canvas(5,5); draw(ax); save(fig,name)

def magnifier(ax):
    ax.add_patch(Circle((4,6),2.6,fill=False,ec=Y,lw=14)); ax.add_patch(Circle((4,6),2.1,fc=W,alpha=0.12,ec="none"))
    ax.plot([5.9,8.8],[4.1,1.2],color=Y,lw=26,solid_capstyle="round")
    ax.add_patch(Arc((4,6),3,3,theta1=110,theta2=170,ec=W,lw=6))
def fingerprint(ax):
    th=np.linspace(0,14*math.pi,1500); r=0.05+0.085*th
    ax.plot(5+r*np.cos(th),5+r*np.sin(th)*1.25,color=Y,lw=5)
def chroma(ax):
    for i,(x,cols) in enumerate([(2,[ "#222",R,"#3a6ff0",Y]),(4.4,["#222",T,"#9b5de5"]),(6.8,["#222","#3a6ff0",R,Y])]):
        ax.add_patch(FancyBboxPatch((x,0.8),1.6,8.4,boxstyle="round,pad=0,rounding_size=0.15",fc=W,ec="none"))
        for j,c in enumerate(cols): ax.add_patch(Ellipse((x+0.8,2.0+j*1.9),1.0,0.75,fc=c,ec="none"))
def fibres(ax):
    for k,c in enumerate([Y,T,W]):
        y=np.linspace(0.5,9.5,200); ax.plot(2.5+k*2.5+0.6*np.sin(y*1.3+k),y,color=c,lw=12,solid_capstyle="round")
def drops(ax):
    for (x,y,s) in [(2.5,7,1.3),(5.5,5,1.0),(7.8,2.8,0.8)]:
        ax.add_patch(Circle((x,y),s,fc=R,ec="none")); ax.add_patch(Polygon([[x-s*0.85,y+s*0.5],[x,y+s*2.6],[x+s*0.85,y+s*0.5]],fc=R,ec="none"))
def helix(ax):
    y=np.linspace(0.5,9.5,300); x1=5+2.2*np.sin(y*1.1); x2=5-2.2*np.sin(y*1.1)
    for yy in np.linspace(0.8,9.2,16):
        a=5+2.2*math.sin(yy*1.1); b=5-2.2*math.sin(yy*1.1); ax.plot([a,b],[yy,yy],color=W,lw=5,alpha=0.8)
    ax.plot(x1,y,color=Y,lw=11); ax.plot(x2,y,color=T,lw=11)
def shoe(ax):
    ax.add_patch(Ellipse((5,6.3),4.2,6.2,fc="none",ec=Y,lw=10)); ax.add_patch(Ellipse((5,1.9),3.2,2.6,fc="none",ec=Y,lw=10))
    for yy in np.arange(4.0,8.8,0.8): ax.plot([3.4,6.6],[yy,yy],color=Y,lw=5,alpha=0.7)
    ax.plot([8.7,8.7],[0.5,9.5],color=W,lw=4)
    for yy in np.arange(0.5,9.6,0.9): ax.plot([8.3,8.7],[yy,yy],color=W,lw=4)
def tubes(ax):
    for x,c,h in [(2.2,W,5),(5,T,3.2),(7.8,R,4.2)]:
        ax.add_patch(FancyBboxPatch((x-0.8,0.8),1.6,8,boxstyle="round,pad=0,rounding_size=0.8",fc="none",ec=Y,lw=8))
        ax.add_patch(FancyBboxPatch((x-0.6,1.0),1.2,h,boxstyle="round,pad=0,rounding_size=0.6",fc=c,ec="none",alpha=0.9))
def camera(ax):
    ax.add_patch(FancyBboxPatch((1.5,4.2),6,2.8,boxstyle="round,pad=0,rounding_size=0.4",fc="none",ec=Y,lw=10,transform=ax.transData))
    ax.add_patch(Circle((7.5,5.6),0.9,fc=R,ec="none")); ax.plot([4.5,4.5],[4.2,1.5],color=Y,lw=10); ax.plot([2.5,6.5],[1.5,1.5],color=Y,lw=10)
    for i,b in enumerate("01101"): ax.text(1.6+i*1.4,8.4,b,fontfamily="Anton",fontsize=44,color=T)
def gavel(ax):
    import matplotlib.transforms as mt
    tr=mt.Affine2D().rotate_deg_around(5,5,-35)+ax.transData
    ax.add_patch(FancyBboxPatch((3.2,6),4,2,boxstyle="round,pad=0,rounding_size=0.3",fc=Y,ec="none",transform=tr))
    ax.add_patch(Rectangle((4.8,1),0.7,5,fc=W,ec="none",transform=tr))
    ax.add_patch(FancyBboxPatch((1,0.4),5,1.1,boxstyle="round,pad=0,rounding_size=0.2",fc=T,ec="none"))

tape(); whorl(); whorl("whorl_red",R,0.16,7)
for n,f in [("L01",magnifier),("L02",fingerprint),("L03",chroma),("L04",fibres),("L05",drops),("L06",helix),("L07",shoe),("L08",tubes),("L09",camera),("L10",gavel)]:
    line_art("csi_"+n,f)
print(sorted(os.listdir(OUT)))
