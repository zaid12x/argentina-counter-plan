# Real-data dashboard: Argentina vs ALG/JOR/EGY, 2026 WC (ESPN API gameIds 760433/760483/760509)
# Shots parsed from ESPN commentary; xG reconstructed from event descriptions (zone/type-based model).
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

plt.rcParams.update({
    'figure.facecolor': '#0d1117', 'axes.facecolor': '#161b22',
    'axes.edgecolor': '#30363d', 'axes.labelcolor': '#e6edf3',
    'text.color': '#e6edf3', 'xtick.color': '#8b949e', 'ytick.color': '#8b949e',
    'grid.color': '#21262d', 'font.size': 9, 'axes.titlesize': 11, 'axes.titleweight': 'bold'})

ARG = '#74acdf'; OPP = {'Algeria': '#2ecc71', 'Jordan': '#e74c3c', 'Egypt': '#f1c40f'}

# (minute, team, xg, is_goal, player)
shots = {
 'Algeria': [
  (17,'A',0.06,1,'Messi'),(37,'A',0.03,0,''),(42,'A',0.04,0,''),(50,'A',0.12,0,''),
  (51,'A',0.05,0,''),(54,'A',0.15,0,''),(60,'A',0.05,0,''),(60,'A',0.35,1,'Messi'),
  (66,'A',0.05,0,''),(76,'A',0.35,1,'Messi'),
  (41,'O',0.12,0,''),(44,'O',0.04,0,''),(45,'O',0.04,0,''),(49,'O',0.10,0,''),
  (57,'O',0.04,0,''),(69,'O',0.05,0,''),(86,'O',0.04,0,'')],
 'Jordan': [
  (13,'A',0.20,0,''),(19,'A',0.07,1,'Lo Celso FK'),(28,'A',0.45,0,'bar'),(31,'A',0.79,1,'Lautaro pen'),
  (50,'A',0.15,0,''),(59,'A',0.04,0,''),(65,'A',0.06,0,''),(80,'A',0.08,1,'Messi FK'),
  (82,'A',0.05,0,''),(86,'A',0.10,0,''),(91,'A',0.35,0,''),
  (35,'O',0.04,0,''),(35,'O',0.04,0,''),(38,'O',0.12,0,''),(51,'O',0.05,0,''),
  (55,'O',0.30,1,'Al-Tamari')],
 'Egypt': [
  (21,'A',0.79,0,'pen saved'),(28,'A',0.12,0,''),(29,'A',0.04,0,''),(38,'A',0.05,0,''),
  (39,'A',0.30,0,''),(43,'A',0.04,0,''),(47,'A',0.05,0,''),(53,'A',0.04,0,''),
  (58,'A',0.04,0,''),(61,'A',0.25,0,''),(70,'A',0.03,0,''),(74,'A',0.15,0,''),
  (75,'A',0.20,0,''),(78,'A',0.15,0,''),(79,'A',0.15,1,'Romero'),(82,'A',0.30,0,''),
  (83,'A',0.35,1,'Messi'),(92,'A',0.25,1,'Enzo'),
  (15,'O',0.15,1,'Y.Ibrahim'),(35,'O',0.03,0,''),(67,'O',0.35,1,'Zico'),
  (77,'O',0.05,0,''),(92,'O',0.12,0,'')]}

# fouls by losing team (from commentary), yellow-card minutes
fouls = {'Algeria':[34,36,46,48,63,64,75,82],
         'Jordan':[17,41,47,48,49,64,67,79,85,88,94],
         'Egypt':[18,30,33,44,52,55,58,64,89,93,94,98]}
cards = {'Algeria':[], 'Jordan':[17,64,94], 'Egypt':[93,94,98,102]}
conceded = {'Algeria':[17,60,76],'Jordan':[19,31,80],'Egypt':[79,83,92]}

# verified box score (ESPN)
box = {  # poss, shots, SOT, passes, pass%, tackles_won, tackles, interceptions, clearances
 'Algeria':[52.2,7,1,609,92,10,17,8,12],
 'Jordan':[26.7,5,1,285,80,8,16,19,13],
 'Egypt':[36.4,5,2,349,82,7,16,9,44]}
arg_box = {'Algeria':[47.8,10,6,561,90],'Jordan':[73.3,12,4,801,92],'Egypt':[63.6,19,7,602,90]}

fig = plt.figure(figsize=(16,19))
gs = fig.add_gridspec(4,3, height_ratios=[1.1,1,1,1], hspace=0.42, wspace=0.28,
                      left=0.06, right=0.97, top=0.93, bottom=0.05)
fig.suptitle('ARGENTINA vs ALGERIA / JORDAN / EGYPT — 2026 FIFA WORLD CUP\n'
             'Real event data: ESPN API (gameIds 760433 / 760483 / 760509) · xG reconstructed from commentary events',
             fontsize=14, fontweight='bold', color='#e6edf3', y=0.985)

# ROW 1: cumulative xG race per match
scores = {'Algeria':'3-0','Jordan':'3-1','Egypt':'3-2'}
for i,(opp,ev) in enumerate(shots.items()):
    ax = fig.add_subplot(gs[0,i])
    for side,color,lbl in [('A',ARG,'Argentina'),('O',OPP[opp],opp)]:
        e = sorted([s for s in ev if s[1]==side])
        t = [0]+[s[0] for s in e]+[95]; c = np.concatenate([[0],np.cumsum([s[2] for s in e])])
        c = np.append(c, c[-1])
        ax.step(t,c,where='post',color=color,lw=2.2,label=f'{lbl} ({c[-1]:.2f} xG)')
        for s in e:
            if s[3]:
                y = sum(x[2] for x in e if x[0]<=s[0])
                ax.scatter(s[0],y,s=90,color=color,edgecolor='white',zorder=5)
                ax.annotate(f"{s[4]} {s[0]}'",(s[0],y),textcoords='offset points',
                            xytext=(4,8),fontsize=7,color='#e6edf3')
    ax.set_title(f'Argentina {scores[opp]} {opp} — Cumulative xG race')
    ax.set_xlabel('Minute'); ax.set_ylabel('Cumulative xG (reconstructed)')
    ax.legend(loc='upper left',fontsize=8,facecolor='#161b22',edgecolor='#30363d')
    ax.grid(alpha=0.4); ax.set_xlim(0,96)

# ROW 2 LEFT: goals conceded timing (the collapse window)
ax = fig.add_subplot(gs[1,0])
bins = [0,15,30,45,60,75,96]; labels15=['0-15','15-30','30-45','45-60','60-75','75-90+']
bottom = np.zeros(6)
for opp in conceded:
    h,_ = np.histogram(conceded[opp],bins=bins)
    ax.bar(labels15,h,bottom=bottom,color=OPP[opp],label=opp,width=0.65)
    bottom += h
ax.axvspan(4.5,5.5,color='#e74c3c',alpha=0.12)
ax.set_title('Goals conceded to Argentina by 15-min window\n5 of 9 goals in final quarter — the collapse zone')
ax.set_ylabel('Goals conceded'); ax.legend(fontsize=8,facecolor='#161b22',edgecolor='#30363d')
ax.set_yticks(range(0,6))

# ROW 2 MID: fouls per window (fatigue signature)
ax = fig.add_subplot(gs[1,1])
x = np.arange(6); w=0.26
for j,opp in enumerate(fouls):
    h,_ = np.histogram(fouls[opp],bins=bins)
    ax.bar(x+(j-1)*w,h,w,color=OPP[opp],label=opp)
    ch,_ = np.histogram(cards[opp],bins=bins)
    for k in range(6):
        if ch[k]: ax.annotate('🟨'*0 + 'Y'*ch[k],(x[k]+(j-1)*w,h[k]+0.08),ha='center',fontsize=8,color='#f1c40f',fontweight='bold')
ax.set_xticks(x); ax.set_xticklabels(labels15)
ax.set_title('Fouls committed by 15-min window (Y = yellow cards)\nFatigue expresses as fouling — Egypt: 4 yellows after 90\'')
ax.set_ylabel('Fouls'); ax.legend(fontsize=8,facecolor='#161b22',edgecolor='#30363d')

# ROW 2 RIGHT: possession vs threat conversion (sterile possession trap)
ax = fig.add_subplot(gs[1,2])
for opp in box:
    p = box[opp]; conv = p[2]/p[3]*100  # SOT per 100 passes
    ax.scatter(p[0],conv,s=260,color=OPP[opp],edgecolor='white',zorder=5)
    ax.annotate(opp,(p[0],conv),textcoords='offset points',xytext=(0,14),ha='center',fontsize=9,fontweight='bold')
    a = arg_box[opp]; aconv = a[2]/a[3]*100
    ax.scatter(a[0],aconv,s=260,color=ARG,edgecolor='white',zorder=5,marker='D')
    ax.annotate(f'ARG (v {opp[:3]})',(a[0],aconv),textcoords='offset points',xytext=(0,-18),ha='center',fontsize=8,color=ARG)
ax.set_xlabel('Possession %'); ax.set_ylabel('Shots on target per 100 passes')
ax.set_title('The sterile-possession trap\nAlgeria: most ball, least threat (0.16 SOT/100 passes)')
ax.grid(alpha=0.4)

# ROW 3 LEFT: defensive activity profile
ax = fig.add_subplot(gs[2,0])
cats = ['Tackles won','Interceptions','Clearances']
x = np.arange(3); w=0.26
for j,opp in enumerate(box):
    p = box[opp]
    ax.bar(x+(j-1)*w,[p[5],p[7],p[8]],w,color=OPP[opp],label=opp)
ax.set_xticks(x); ax.set_xticklabels(cats)
ax.set_title('Defensive activity profile (verified)\nEgypt 44 clearances = late-game siege state')
ax.legend(fontsize=8,facecolor='#161b22',edgecolor='#30363d')

# ROW 3 MID: tackle success %
ax = fig.add_subplot(gs[2,1])
teams = list(box)+['ARG v ALG','ARG v JOR','ARG v EGY']
vals = [box[o][5]/box[o][6]*100 for o in box]+[19/27*100,5/14*100,15/20*100]
cols = [OPP[o] for o in box]+[ARG]*3
b = ax.barh(teams,vals,color=cols)
for bi,v in zip(b,vals): ax.annotate(f'{v:.0f}%',(v+1,bi.get_y()+bi.get_height()/2),va='center',fontsize=9)
ax.axvline(50,color='#8b949e',ls='--',lw=1)
ax.set_title('Duel quality: tackle success %\nEgypt 44% & Jordan 50% = legs gone')
ax.set_xlim(0,100); ax.invert_yaxis()

# ROW 3 RIGHT: how the 9 Argentina goals were created
ax = fig.add_subplot(gs[2,2])
src = {'Open play\n(box)':3,'Free kick\n(direct)':3,'Penalty':1,'Cross →\nheader':2}
wed,_,at = ax.pie(src.values(),labels=src.keys(),autopct=lambda p:f'{int(round(p*9/100))}',
       colors=['#74acdf','#e74c3c','#f1c40f','#9b59b6'],startangle=90,
       wedgeprops={'edgecolor':'#0d1117','linewidth':2},textprops={'fontsize':9})
for t in at: t.set_color('#0d1117'); t.set_fontweight('bold')
ax.set_title('Anatomy of Argentina\'s 9 goals\n6 of 9 from set pieces / crosses — not open-play carving')

# ROW 4: shot timelines (event strips) per match
for i,(opp,ev) in enumerate(shots.items()):
    ax = fig.add_subplot(gs[3,i])
    for s in ev:
        y = 1 if s[1]=='A' else 0
        color = ARG if s[1]=='A' else OPP[opp]
        if s[3]:
            ax.scatter(s[0],y,s=s[2]*900+60,color=color,edgecolor='white',lw=1.5,zorder=5)
        else:
            ax.scatter(s[0],y,s=s[2]*900+20,color=color,alpha=0.45,zorder=4)
    for m in conceded[opp]: ax.axvline(m,color='#e74c3c',alpha=0.25,lw=1)
    ax.set_yticks([0,1]); ax.set_yticklabels([opp,'Argentina'])
    ax.set_ylim(-0.6,1.6); ax.set_xlim(0,96); ax.set_xlabel('Minute')
    ax.set_title(f'Shot event strip — size = xG, solid = goal')
    ax.grid(axis='x',alpha=0.35)

import os
out = os.path.join(os.path.dirname(__file__), '..', 'assets', 'analysis-dashboard.png')
fig.savefig(out,dpi=110,facecolor='#0d1117')
print('saved',out)

