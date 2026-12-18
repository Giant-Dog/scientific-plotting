"""Offline gallery. All values and processes are illustrative."""
import argparse
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np
from paper import style, decisions, groups, fields, three_rules


def comparison(values, version='final'):
    early=version=='early'
    fig,axes=plt.subplots(1,2,figsize=(8.1,2.2) if early else (4.72,2.04),layout='constrained' if early else None)
    if not early:
        fig.subplots_adjust(left=.093,right=.99,top=.96,bottom=.23,wspace=.31)
    for j,ax in enumerate(axes):
        labels=['甲','乙','丙'] if not j else ['甲 / 乙','甲 / 丙','乙 / 丙']
        ax.set_xticks(range(4),['A','B','C','D'])
        ax.set_ylabel(['响应比例 (%)','分歧比例 (%)'][j])
        if early:
            ax.spines[['right','top']].set_visible(False)
            ax.tick_params(top=False,right=False,direction='out')
            ax.grid(axis='y',alpha=.23)
            for i,color in enumerate(['#164974','#008678','#BC521A']):
                ax.bar(np.arange(4)+.245*(i-1),values[j][i],.23,color=color,label=labels[i])
            ax.legend(frameon=False,ncol=3,loc='lower center',bbox_to_anchor=(.5,.99))
            continue
        groups(ax,values[j],labels,spacing=(.223,.207) if version=='touching' else None)
        ax.set_xlim(-.54,3.54)
        ax.set_ylim(0,max([75,1.6][j],1.08*np.max(values[j])))
        ax.set_yticks([0,.5,1,1.5] if j else [0,20,40,60])
        ax.set_xlabel(['(a) 响应时长占比','(b) 分歧时长占比'][j],labelpad=4)
        ax.legend(loc='upper left' if j else 'upper right',borderaxespad=.28).get_frame().set_linewidth(.55)
    return fig


def route(titles, rows):
    # Point coordinates, parallel independent chains. Generic synthetic example.
    if len(titles)!=2 or len(rows)!=2 or any(len(x)!=4 for x in rows):
        raise ValueError("Use two chains of four nodes")
    fig=plt.figure(figsize=(5.2,2.05))
    ax=fig.add_axes([0,0,1,1],xlim=(0,374),ylim=(0,148))
    ax.axis('off')
    for y,title,nodes in zip([81,5],titles,rows):
        ax.add_patch(FancyBboxPatch((4,y),366,62,boxstyle='round,pad=0,rounding_size=6',
                     fill=False,lw=1.05,ls=(0,(5,3))))
        ax.text(12,y+49,title,fontfamily='Microsoft YaHei',fontsize=9,weight='bold')
        for i,label in enumerate(nodes):
            x=13+93*i
            ax.add_patch(Rectangle((x,y+9),69,29,fill=False,lw=1))
            ax.text(x+34.5,y+23.5,label,ha='center',va='center')
            if i:
                ax.annotate('',(x,y+23.5),(x-24,y+23.5),arrowprops=dict(arrowstyle='-|>',color='k',
                            lw=1.02,shrinkA=0,shrinkB=0))
    return fig


def examples():
    # Known synthetic states. Full record and prefix use the same arrays.
    rng=np.random.default_rng(731)
    truth=(np.arange(12000)%43<19).astype(int)
    score=truth+rng.normal(0,.51,len(truth))
    states=np.array([truth]+[np.repeat(score.reshape(-1,n).mean(1)>.54,n) for n in (2,4,8)])
    yield 'states',decisions(states,.5,160),800
    # Construct mutually consistent response and disagreement proportions.
    # Each category has a common active fraction and three disjoint extra intervals.
    extra=np.array([[.42,.34,.24,.6],[.26,.36,.42,.54],[.45,.52,.3,.66]])
    values=[extra+np.array([41,56,36,12]),np.array([extra[i]+extra[j] for i,j in [(0,1),(0,2),(1,2)]])]
    for v in ['early','touching','final']:
        yield v,comparison(values,v),500
    t=np.arange(300)[None,:]
    f=np.arange(160)[:,None]
    noise=rng.normal(-12,4,(3,160,300))
    db=noise+np.array([32*((t%90)<36)*(abs(f-80)<53),
                       26*(abs(f-38-t*.3)<6),9*((t%60)<17)*(abs(f-49)<35)])
    yield 'fields',fields(db,(0,20,0,40),['脉冲','扫频','弱脉冲'],(-25,35)),500
    yield 'route',route(['模拟数据生成','输出结果复核'],
        [['设定周期','生成波形','叠加噪声','保存样本'],['读取样本','计算均值','对照真值','记录误差']]),450
    fig=plt.figure(figsize=(4.7,1.24))
    three_rules(fig.add_axes([.04,.06,.92,.88]),['方案','样本数','均值 (ms)','标准差 (ms)'],
                [['A','60','4.12','0.23'],['B','60','4.08','0.31'],['C','60','4.25','0.19']],
                [.18,.2,.27,.35])
    yield 'table',fig,500


def render(out, formats):
    out.mkdir(exist_ok=True,parents=True)
    with style():
        for name,fig,dpi in examples():
            for ext in formats:
                meta={'Title':'Synthetic example / 模拟示例'}
                if ext=='pdf':
                    meta['CreationDate']=None
                if ext=='svg':
                    meta['Date']=None
                fig.savefig(out/(name+'.'+ext),dpi=dpi,metadata=meta)
            plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    parser.add_argument('--formats',nargs='+',choices=['png','svg','pdf'],default=['png'])
    args=parser.parse_args()
    render(args.output,args.formats)
