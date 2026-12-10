from slidefigs_lib import *
import numpy as np
# calibration data: supervision task, 3 runs x 5 PLCs
cal=[("1","plc1",260.1,1210.3,165.4,67.5),("1","plc2",264.9,2487.8,168.2,66.1),("1","plc3",212.9,996.3,127.1,48.2),("1","plc4",201.3,1119.3,138.7,42.8),("1","plc5",170.0,812.1,114.9,45.6),
("2","plc1",171.9,1360.8,116.7,49.6),("2","plc2",359.4,1096.2,242.1,98.4),("2","plc3",458.6,1551.5,326.1,114.0),("2","plc4",524.8,1592.0,327.6,146.6),("2","plc5",373.3,1739.9,246.8,93.3),
("3","plc1",264.1,997.5,152.5,73.1),("3","plc2",238.6,1469.1,178.0,51.4),("3","plc3",144.7,704.3,98.4,38.1),("3","plc4",260.5,5312.3,176.7,67.7),("3","plc5",159.7,777.5,95.3,36.3)]
# 1) p50 and p99 per calibration
fig,ax=plt.subplots(figsize=(6.4,3.0)); x=np.arange(15)
for i in range(15): ax.plot([x[i],x[i]],[cal[i][2],cal[i][3]],color="#c3cad4",lw=1.2,zorder=1)
ax.scatter(x,[c[2] for c in cal],color=TEAL,s=22,zorder=3,label="median (p50)"); ax.scatter(x,[c[3] for c in cal],color=ORANGE,s=22,zorder=3,label="99th percentile (p99)")
ax.set_yscale("log"); ax.set_ylim(100,8000); ax.set_ylabel("round-trip time (ms, log scale)")
ax.set_xticks(x); ax.set_xticklabels([c[1][-1] for c in cal],fontsize=8); ax.set_xlabel("PLC number within each run (runs 1, 2 and 3 side by side)")
for k in (4.5,9.5): ax.axvline(k,color=GRAY,ls=":",lw=0.8)
for k,lab in zip((2,7,12),("run 1","run 2","run 3")): ax.text(k,6200,lab,ha="center",fontsize=8,color=GRAY)
ax.legend(frameon=False,loc="lower center",bbox_to_anchor=(0.5,1.0),fontsize=8,ncol=2); ax.grid(axis="y",alpha=0.25)
save(fig,"cal_p50_p99")
# 2) delay split medians
fig,ax=plt.subplots(figsize=(6.4,2.9))
up=[c[4] for c in cal]; dn=[c[5] for c in cal]
ax.bar(x,up,color=NAVY,label="uplink (median)",width=0.7); ax.bar(x,dn,bottom=up,color=TEAL,label="downlink (median)",width=0.7)
ax.set_xticks(x); ax.set_xticklabels([c[1][-1] for c in cal],fontsize=8); ax.set_ylabel("median delay (ms)"); ax.set_xlabel("PLC number within each run (runs 1, 2 and 3 side by side)")
for k in (4.5,9.5): ax.axvline(k,color=GRAY,ls=":",lw=0.8)
ax.legend(frameon=False,fontsize=8,loc="upper left"); ax.grid(axis="y",alpha=0.25)
save(fig,"delay_split")
# 3) delay vs path loss
fig,ax=plt.subplots(figsize=(4.6,2.8))
pl=[14,28,36]; md=[165,315,705]
b=ax.bar([str(p)+" dB" for p in pl],md,color=[TEAL,TEAL,ORANGE],width=0.55)
for r,v in zip(b,md): ax.text(r.get_x()+r.get_width()/2,v+15,f"{v} ms",ha="center",fontsize=8.5)
ax.set_ylabel("median round trip (ms)"); ax.set_xlabel("constant path loss"); ax.set_ylim(0,820); ax.grid(axis="y",alpha=0.25)
save(fig,"delay_vs_pl")
# 4) E6 vs 5G
fig,(a1,a2)=plt.subplots(1,2,figsize=(6.4,2.9),gridspec_kw={"width_ratios":[1,1]})
b5=[4,4,4,4,4,3,5,6,3,3]; b0=[19,20,20]
rng=np.random.default_rng(1)
a1.scatter(np.zeros(3)+rng.uniform(-.08,.08,3),b0,color=GREEN,s=34,zorder=3); a1.scatter(1+rng.uniform(-.12,.12,10),b5,color=ORANGE,s=34,zorder=3)
a1.set_xticks([0,1]); a1.set_xticklabels(["no 5G\\n(3 runs)".replace("\\n","\n"),"5G\n(10 runs)"]); a1.set_xlim(-0.6,1.6); a1.set_ylim(0,25); a1.set_ylabel("tasks classified as Class B (of 25)"); a1.grid(axis="y",alpha=0.25)
m5=[0.0,12.1,14.7,8.1,2.7,2.1,3.6,28.6,0.0,0.6]; m0=[0.1,0.0,0.0]
a2.scatter(np.zeros(3)+rng.uniform(-.08,.08,3),m0,color=GREEN,s=34,zorder=3); a2.scatter(1+rng.uniform(-.12,.12,10),m5,color=ORANGE,s=34,zorder=3)
a2.axhline(5,color=RED,ls="--",lw=0.9); a2.text(1.55,5.6,"5 %",color=RED,fontsize=8,ha="right")
a2.set_xticks([0,1]); a2.set_xticklabels(["no 5G\n(3 runs)","5G\n(10 runs)"]); a2.set_xlim(-0.6,1.6); a2.set_ylim(-1,31); a2.set_ylabel("Class B requests that missed (%)"); a2.grid(axis="y",alpha=0.25)
fig.tight_layout(); save(fig,"e6_vs_5g")
# 5) per run miss rate (10 runs)
fig,ax=plt.subplots(figsize=(6.4,2.8)); lab=[str(i) for i in range(1,11)]
cols=[RED if v>5 else TEAL for v in m5]
ax.bar(lab,m5,color=cols,width=0.65)
for i,v in enumerate(m5): ax.text(i,v+0.6,f"{v:.1f}",ha="center",fontsize=8)
ax.axhline(5,color=GRAY,ls="--",lw=0.9); ax.text(9.45,5.6,"5 %",fontsize=8,color=GRAY,ha="right")
ax.set_xlabel("run (5G, static classification, no monitor)"); ax.set_ylabel("miss rate (%)"); ax.set_ylim(0,33); ax.grid(axis="y",alpha=0.25)
save(fig,"miss_per_run")
# 6) scaling
fig,ax=plt.subplots(figsize=(4.8,2.8))
sc={2:[0.0,26.7,0.7,0.0,0.2,1.9],3:[1.9,1.1,2.5,0.0],5:[24.1,0.0]}
for k,(n,v) in enumerate(sc.items()):
    ax.scatter(np.full(len(v),k)+rng.uniform(-.1,.1,len(v)),v,color=TEAL,s=30,zorder=3)
    ax.plot([k-.25,k+.25],[np.mean(v)]*2,color=ORANGE,lw=2,zorder=2)
ax.set_xticks([0,1,2]); ax.set_xticklabels(["2 PLCs\n(6 runs)","3 PLCs\n(4 runs)","5 PLCs\n(2 runs)"]); ax.set_ylabel("miss rate of a run (%)"); ax.set_xlim(-0.6,2.6); ax.grid(axis="y",alpha=0.25)
ax.text(2.55,29,"orange line = mean",fontsize=8,color=ORANGE,ha="right")
save(fig,"scaling")
# 7) E8 effect
fig,(a1,a2)=plt.subplots(1,2,figsize=(6.4,2.9))
w=0.35; X=np.arange(2)
a1.bar(X-w/2,[25.3,29.7],w,color=RED,label="monitor off"); a1.bar(X+w/2,[0.0,6.6],w,color=GREEN,label="monitor on")
for i,v in enumerate([25.3,29.7]): a1.text(i-w/2,v+0.7,f"{v}",ha="center",fontsize=8)
for i,v in enumerate([0.0,6.6]): a1.text(i+w/2,v+0.7,f"{v}",ha="center",fontsize=8)
a1.set_xticks(X); a1.set_xticklabels(["run 1","run 2"]); a1.set_ylabel("Class B requests that missed (%)"); a1.set_ylim(0,46); a1.legend(frameon=False,fontsize=8,loc="upper left"); a1.grid(axis="y",alpha=0.25)
a2.bar(X-w/2,[659,960],w,color=RED); a2.bar(X+w/2,[344,258],w,color=GREEN)
for i,v in enumerate([659,960]): a2.text(i-w/2,v+15,str(v),ha="center",fontsize=8)
for i,v in enumerate([344,258]): a2.text(i+w/2,v+15,str(v),ha="center",fontsize=8)
a2.set_xticks(X); a2.set_xticklabels(["run 1","run 2"]); a2.set_ylabel("Class B requests sent through 5G"); a2.set_ylim(0,1100); a2.grid(axis="y",alpha=0.25)
fig.tight_layout(); save(fig,"e8_effect")
# 8) E8 timeline
fig,(a1,a2)=plt.subplots(2,1,figsize=(6.4,3.4),sharex=True,gridspec_kw={"height_ratios":[3,1.2]})
r1={"plc4 supervision":[(0,6.6),(13.7,30.8)],"plc5 batch_counter":[(0.2,6.6),(13.8,29.4)],"plc5 supervision":[(0.2,6.6),(13.8,26.2)]}
for k,(n,iv) in enumerate(r1.items()):
    for s_,e_ in iv: a1.barh(k,e_-s_,left=s_,height=0.55,color=RED,alpha=0.85)
a1.set_yticks(range(3)); a1.set_yticklabels(list(r1.keys()),fontsize=8); a1.set_ylim(-0.6,2.6); a1.invert_yaxis(); a1.set_title("run 1",fontsize=8.5,loc="left")
r2={"plc4 supervision":[(0,7.1),(13.8,31.2),(41.4,49.5)]}
for k,(n,iv) in enumerate(r2.items()):
    for s_,e_ in iv: a2.barh(k,e_-s_,left=s_,height=0.55,color=RED,alpha=0.85)
a2.set_yticks([0]); a2.set_yticklabels(list(r2.keys()),fontsize=8); a2.set_title("run 2",fontsize=8.5,loc="left"); a2.set_ylim(-0.6,0.6)
a2.set_xlabel("time since the first detection of the outage (s)"); a2.set_xlim(-1,52)
for a in (a1,a2): a.grid(axis="x",alpha=0.25)
fig.tight_layout(); save(fig,"e8_timeline")
