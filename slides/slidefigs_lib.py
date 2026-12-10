import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
K=1.5
_sub=plt.subplots
def _s(*a,**k):
    if "figsize" in k: k["figsize"]=(k["figsize"][0]/K,k["figsize"][1]/K)
    return _sub(*a,**k)
plt.subplots=_s
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
plt.rcParams.update({"font.family":"Liberation Serif","font.size":9.5,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.titlesize":10,"axes.labelsize":10,"figure.dpi":300,"savefig.dpi":300})
NAVY="#1f3a5f"; TEAL="#2a7f8e"; ORANGE="#d9822b"; GRAY="#6b7280"; LIGHT="#eef2f7"; RED="#b23a48"; GREEN="#3d8b5a"
def box(ax,x,y,w,h,text,fc=LIGHT,ec=NAVY,fs=9,bold=False,tc="black",lw=1.2,style="round,pad=0.02,rounding_size=0.06"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=style,fc=fc,ec=ec,lw=lw))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=fs,color=tc,fontweight="bold" if bold else "normal",linespacing=1.25)
def arrow(ax,p,q,text=None,color=NAVY,ls="-",lw=1.3,fs=8,off=(0,0.08),ha="center",style="-|>",rad=0.0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle=style,mutation_scale=10,color=color,lw=lw,ls=ls,connectionstyle=f"arc3,rad={rad}"))
    if text:
        ax.text((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1],text,ha=ha,va="bottom",fontsize=fs,color=color)
def canvas(w,h,xlim,ylim):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off"); return fig,ax
def save(fig,name):
    fig.savefig(f"slidefigs/{name}.png",bbox_inches="tight",pad_inches=0.05,facecolor="white"); plt.close(fig)
