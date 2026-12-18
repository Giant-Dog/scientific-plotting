"""Personal figure components. Pass fractions to decisions, axis units to groups."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.font_manager import findfont
from matplotlib.patches import Patch, Rectangle
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
STYLE = ROOT/'assets/styles/paper.mplstyle'
SERIES = [('#96b8d1',''), ('#b6d9cd','///'), ('#f2ceae','xxx')]
INK, IDLE = '#173d60', '#e5e9ed'


def style():
    for name in ['Times New Roman','SimSun']:
        findfont(name, fallback_to_default=False)
    return plt.style.context(STYLE)


def pct(x):
    return str((Decimal(str(x))*100).quantize(Decimal('.1'), rounding=ROUND_HALF_UP))+'%'


def grid(ax, direction='y'):
    ax.grid(axis=direction, color='.55', ls='--', lw=.5, alpha=.5, zorder=0)


def groups(ax, matrix, labels, *, metrics=False, spacing=None):
    """Three series per category. metrics order is false alarm, miss, busy."""
    y = np.asarray(matrix, float)
    if y.ndim != 2 or y.shape[0]!=3 or len(labels)!=3 or not np.isfinite(y).all():
        raise ValueError('Expected three finite rows and three labels')
    dx, width = spacing or ((.25,.22) if metrics else (.247,.190))
    if not 0 < width < dx or 2*dx+width >= 1:
        raise ValueError('Overlapping bars or groups')
    grid(ax)
    for i, ((color, hatch), row) in enumerate(zip(SERIES[::-1] if metrics else SERIES,y)):
        bars = ax.bar(np.arange(len(row))+(i-1)*dx,row,width,color=color,hatch=hatch,
                      edgecolor='black',linewidth=.65,label=labels[i])
        if metrics:
            ax.bar_label(bars,labels=[pct(v) for v in row],padding=1.25,fontsize=8,
                         bbox=dict(facecolor='white',edgecolor='none',pad=.2))


def statistics(states):
    """Equal-duration cells, first row truth. Undefined rates must not become zero."""
    s = np.asarray(states)
    if s.ndim!=2 or not np.isin(s,[0,1]).all():
        raise ValueError('Align binary rows first; handle missing samples separately')
    truth, pred = s[0].astype(bool), s[1:].astype(bool)
    if not truth.any() or truth.all():
        raise ValueError('Undefined conditional rate; report N/A')
    return np.array([pred[:,~truth].mean(1),(~pred[:,truth]).mean(1),pred.mean(1)])


def decisions(states, dt_us, count, labels=('1','2','4')):
    rates = statistics(states)
    if len(states)!=4 or len(labels)!=3 or dt_us<=0 or not 0<count<=len(states[0]):
        raise ValueError('Expected truth + 3 aligned rows, positive step and valid interval')
    local = np.asarray(states,dtype=bool)[:,:count]
    for row,label in zip(np.asarray(states)[1:],labels):
        step = float(label)/dt_us
        if step<1 or not np.isclose(step,round(step)) or np.any((np.flatnonzero(np.diff(row))+1)%round(step)):
            raise ValueError("Check duration, alignment and label units")
    edges = np.arange(count+1)*dt_us
    fig = plt.figure(figsize=(4.8,3.68))
    a = fig.add_axes([.095,.635,.789,.28])
    b = fig.add_axes([.095,.13,.89,.344])
    handles = [Line2D([],[],color=INK,lw=.9,label='判决电平'),
               Patch(facecolor=IDLE,edgecolor='.45',lw=.5,label='真实闲且判闲')]
    for name,(color,hatch) in zip(['虚警','漏检'],SERIES[::-1]):
        handles.append(Patch(facecolor=color,edgecolor='k',lw=.65,hatch=hatch,label=name))
    a.legend(handles=handles,ncol=4,loc='lower center',bbox_to_anchor=(.5,1.045),
             borderaxespad=0).get_frame().set_linewidth(.55)
    a.text(1.072,1.14,'忙占比',transform=a.transAxes,ha='center',va='center')
    for i,v in enumerate(local):
        code = np.where(v==local[0],v.astype(int),np.where(v,2,3))
        cuts = np.r_[0,np.flatnonzero(np.diff(code))+1,count]
        y = 3-i-.285
        for l,r in zip(cuts,cuts[1:]):
            c = code[l]
            if c==1:
                continue
            color,hatch = (IDLE,'') if c==0 else SERIES[4-c]
            a.add_patch(Rectangle((edges[l],y),edges[r]-edges[l],.57,facecolor=color,
                                  edgecolor='k' if c else 'none',hatch=hatch,lw=.38))
        a.stairs(y+.57*v,edges,baseline=None,color=INK,lw=.77,zorder=3)
        a.text(1.072,3-i,pct(v.mean()),transform=a.get_yaxis_transform(),ha='center',va='center')
    a.set(xlim=(0,edges[-1]),ylim=(-.52,3.52),yticks=[3,2,1,0],
          yticklabels=['真值']+[str(x)+' μs' for x in labels])
    a.tick_params(axis='y',length=0,pad=4)
    a.tick_params(axis="x",length=2.5)
    b.tick_params(axis="x",length=2.5)
    a.set_xlabel('时间 (μs)',labelpad=1)
    grid(a,'x')
    groups(b,rates,['虚警率','漏检率','忙占比'],metrics=True)
    b.set(xlim=(-.5,2.5),ylim=(0,max(.695,rates.max()*1.36)),xticks=range(3),xticklabels=labels)
    b.yaxis.set_major_formatter(PercentFormatter(1,0))
    b.legend(loc='upper center',ncol=3,borderaxespad=.32).get_frame().set_linewidth(.55)
    b.set_xlabel('功率平均窗长 (μs)',labelpad=1)
    fig.text(.53,.505,f'(a) 前 {edges[-1]:g} μs 的忙闲判决序列',ha='center')
    fig.text(.53,.006,f'(b) 完整 {len(states[0])*dt_us/1000:g} ms 的判决统计',ha='center',va='bottom')
    return fig


def fields(db, extent, names, limits, unit='相对功率 (dB)'):
    """Three [frequency,time] panels, extent is outer edges, not bin centers."""
    data = np.asarray(db)
    if data.ndim!=3 or len(data)!=3 or len(names)!=3 or not np.isfinite(data).all():
        raise ValueError('Expected 3 aligned fields')
    lo,hi = limits
    if not lo<hi or extent[0]>=extent[1] or extent[2]>=extent[3]:
        raise ValueError('Invalid limits')
    fig,axes=plt.subplots(1,3,figsize=(4.76,1.8),sharey=True)
    fig.subplots_adjust(left=.111,right=.85,bottom=.3,top=.96,wspace=.14)
    for i,(ax,z) in enumerate(zip(axes,data)):
        im=ax.imshow(z,extent=extent,cmap='gray_r',vmin=lo,vmax=hi,origin='lower',
                     aspect='auto',interpolation='nearest')
        ax.tick_params(length=2,pad=2)
        ax.set_xlabel(f'时间 (ms)\n({chr(97+i)}) {names[i]}',labelpad=1.5,fontsize=8.5)
    axes[0].set_ylabel('频率 (MHz)')
    extend = ('neither','min','max','both')[int(data.min()<lo)+2*int(data.max()>hi)]
    c=fig.colorbar(im,cax=fig.add_axes([.865,.3,.017,.66]),extend=extend)
    c.ax.tick_params(length=2)
    c.set_label(unit,labelpad=2)
    return fig


def three_rules(ax, header, rows, widths):
    """Matplotlib analogue of Word three-line tables. Values preformatted."""
    if not np.isclose(sum(widths),1) or any(len(row)!=len(header) for row in rows):
        raise ValueError('Check column widths and row lengths')
    ax.axis('off')
    table=ax.table(cellText=rows,colLabels=header,colWidths=widths,cellLoc='center',bbox=[0,0,1,1])
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    for (i,j),cell in table.get_celld().items():
        cell.visible_edges=''
        if i==0:
            cell.get_text().set_weight('bold')
    for y,lw in [(1,1.5),(1-1/(len(rows)+1),.75),(0,1.5)]:
        ax.plot([0,1],[y,y],transform=ax.transAxes,color='black',lw=lw,clip_on=False)
    return table
