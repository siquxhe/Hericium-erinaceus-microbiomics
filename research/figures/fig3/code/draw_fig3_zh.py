"""
Fig 3 中文解读版 — 复用英文版同一份已核实数据（Chen 2017 Fig1 + Tables 2-5）
投稿用英文版保持不变；此版供汇报/解读。accession 与方法名保留英文原文。
"""
import csv, io, statistics as st
from pathlib import Path
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib import font_manager

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = ROOT / "raw_data"; OUT = ROOT / "output"; OUT.mkdir(exist_ok=True)
C_BLUE="#0072B2"; C_ORANGE="#E69F00"; C_GREEN="#009E73"; C_PURPLE="#CC79A7"; C_RED="#D55E00"
SAMPLES=["MK1","MK2","MK3","FB1","FB2","FB3","DK1","DK2","DK3"]
GROUPS={"MK":["MK1","MK2","MK3"],"DK":["DK1","DK2","DK3"],"FB":["FB1","FB2","FB3"]}

raw_rel=[ln for ln in (RAW/"chen2017_fig1_relationships.tsv").open(encoding="utf-8-sig") if not ln.startswith("#")]
corr_lines=[ln for ln in raw_rel if ln.startswith("corr\t")]
corr={r["row"]:{s:float(r[s]) for s in SAMPLES} for r in csv.DictReader(io.StringIO("section\trow\t"+"\t".join(SAMPLES)+"\n"+"".join(corr_lines)),delimiter="\t")}
venn_lines=[ln for ln in raw_rel if ln.startswith("venn\t")]
venn={r["set"]:int(r["count"]) for r in csv.DictReader(io.StringIO("section\tset\tcount\n"+"".join(venn_lines)),delimiter="\t")}
bgc=list(csv.DictReader((l for l in (RAW/"chen2017_bgc_fpkm.tsv").open(encoding="utf-8-sig") if not l.startswith("#")),delimiter="\t"))

cat=defaultdict(list)
for r in bgc: cat[r["category"]].append(float(r["log2_MK_FB"]))
order=["Terpenoid_backbone","Diterpenoid","Sesquiterpenoid","Polyketide_cluster"]
short={"Terpenoid_backbone":"萜类骨架","Diterpenoid":"二萜\n(erinacine)","Sesquiterpenoid":"倍半萜","Polyketide_cluster":"多酮簇"}

fig=plt.figure(figsize=(15.5,5.8),facecolor="white")
gs=fig.add_gridspec(1,3,width_ratios=[1.05,0.85,1.5],wspace=0.42,left=0.045,right=0.985,top=0.86,bottom=0.14)

# A
axA=fig.add_subplot(gs[0,0]); row_order=["MK1","MK2","MK3","FB1","FB2","FB3","DK1","DK2","DK3"]
M=[[corr[r][c] for c in SAMPLES] for r in row_order]
im=axA.imshow(M,cmap="Blues",vmin=0.5,vmax=1.0,aspect="equal")
axA.set_xticks(range(9)); axA.set_xticklabels(SAMPLES,rotation=45,ha="right",fontsize=7)
axA.set_yticks(range(9)); axA.set_yticklabels(row_order,fontsize=7)
for i in range(9):
    for j in range(9):
        axA.text(j,i,f"{M[i][j]:.2f}",ha="center",va="center",fontsize=5.6,color="white" if M[i][j]>0.82 else "#222")
for e in [3,6]: axA.axhline(e-0.5,color="white",lw=1.2); axA.axvline(e-0.5,color="white",lw=1.2)
axA.set_title("A  转录组相关性（9 样本）",fontsize=10.5,loc="left",weight="bold")
cb=fig.colorbar(im,ax=axA,fraction=0.046,pad=0.03); cb.ax.tick_params(labelsize=7); cb.set_label("Pearson r（FPKM）",fontsize=7)
mkdk=st.mean([corr[a][b] for a in GROUPS["MK"] for b in GROUPS["DK"]])
mkfb=st.mean([corr[a][b] for a in GROUPS["MK"] for b in GROUPS["FB"]])
dkfb=st.mean([corr[a][b] for a in GROUPS["DK"] for b in GROUPS["FB"]])
axA.text(0.5,-0.20,f"MK–DK r={mkdk:.3f}  |  MK–FB r={mkfb:.3f}  |  DK–FB r={dkfb:.3f}",transform=axA.transAxes,ha="center",fontsize=7.5,color=C_RED,weight="bold")

# B
axB=fig.add_subplot(gs[0,1]); axB.set_xlim(0,1); axB.set_ylim(0,1.08); axB.axis("off")
axB.set_title("B  基因分配（9,711 表达基因）",fontsize=10.5,loc="left",weight="bold")
for x,y,r,col in [(0.36,0.66,0.19,C_BLUE),(0.62,0.66,0.19,C_PURPLE),(0.49,0.40,0.19,C_GREEN)]:
    axB.add_patch(Circle((x,y),r,fc=col,ec="white",alpha=0.62,lw=1.5))
axB.text(0.24,0.80,"MK",color=C_BLUE,fontsize=10,weight="bold",ha="center")
axB.text(0.78,0.80,"FB",color=C_PURPLE,fontsize=10,weight="bold",ha="center")
axB.text(0.51,0.26,"DK",color=C_GREEN,fontsize=10,weight="bold",ha="center")
axB.text(0.30,0.66,str(venn["MK_only"]),fontsize=10,weight="bold",ha="center")
axB.text(0.72,0.66,str(venn["FB_only"]),fontsize=10,weight="bold",ha="center")
axB.text(0.51,0.30,str(venn["DK_only"]),fontsize=10,weight="bold",ha="center")
axB.text(0.51,0.60,str(venn["all_three"]),fontsize=12,weight="bold",ha="center",color="#222")
axB.text(0.51,0.74,str(venn["MK_and_FB_only"]),fontsize=8,ha="center")
axB.text(0.37,0.47,str(venn["MK_and_DK_only"]),fontsize=8,ha="center",color="white")
axB.text(0.66,0.47,str(venn["DK_and_FB_only"]),fontsize=8,ha="center",color="white")
axB.text(0.5,0.02,"77.1% 核心共有  |  240 组织特异（MK 114 / DK 56 / FB 70）",transform=axB.transAxes,ha="center",fontsize=7,color=C_RED,weight="bold")

# C
axC=fig.add_subplot(gs[0,2]); data=[cat[k] for k in order]
bps=axC.boxplot(data,positions=range(1,5),widths=0.6,patch_artist=True,showfliers=False,medianprops=dict(color="#222",lw=1.4))
for patch,col in zip(bps["boxes"],[C_BLUE,C_BLUE,C_GREEN,C_PURPLE]): patch.set_facecolor(col); patch.set_alpha(0.35)
for k,vals in enumerate(data,1):
    axC.scatter([k]*len(vals),vals,s=14,color="#333",zorder=3,alpha=0.7)
    axC.text(k,2.95,f"菌丝↑{sum(1 for v in vals if v>1)}/子实体↑{sum(1 for v in vals if v<-1)}",ha="center",fontsize=6.8,color=C_RED,weight="bold")
axC.axhline(0,color="#444",lw=0.8,ls="--")
axC.text(4.42,-0.35,"子实体",fontsize=7,color=C_PURPLE,ha="center")
axC.text(4.42,0.85,"菌丝",fontsize=7,color=C_BLUE,ha="center")
axC.set_xticks(range(1,5)); axC.set_xticklabels([short[k] for k in order],fontsize=9)
axC.set_ylabel("log2(FPKM 菌丝 / FPKM 子实体)",fontsize=9); axC.set_ylim(-4.6,3.7)
axC.set_title("C  次生代谢 BGC 的组织偏好",fontsize=10.5,loc="left",weight="bold")
axC.grid(axis="y",ls=":",alpha=0.4)
axC.annotate("Her1A2028 PKS\nlog2=-2.60（子实体 6 倍）",xy=(4,-2.60),xytext=(2.6,-3.9),fontsize=7,color=C_PURPLE,arrowprops=dict(arrowstyle="->",color=C_PURPLE,lw=1))
axC.annotate("倍半萜合成酶\n偏菌丝（均值+0.45）",xy=(3,0.68),xytext=(1.4,2.35),fontsize=7,color=C_BLUE,arrowprops=dict(arrowstyle="->",color=C_BLUE,lw=1))

fig.suptitle("猴头菇次生代谢的组织特异表达图谱（重整理 Chen 2017 已发表数据）",fontsize=12.5,weight="bold",y=0.98)
fig.text(0.5,0.022,"数据来源：Chen et al. 2017 Sci Rep 7:10151（Fig 1、Table 2-5），基于已发表数值重新可视化，无新数据、无编造。log2(菌丝/子实体)>0 = 偏菌丝。",ha="center",fontsize=7,color="#444")
fig.savefig(OUT/"fig_g3_express_gradient_zh.pdf",format="pdf",bbox_inches="tight")
fig.savefig(OUT/"fig_g3_express_gradient_zh.png",format="png",dpi=300,bbox_inches="tight")
print("saved ZH version")
