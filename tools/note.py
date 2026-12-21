"""Typeset the illustrated note from the packaged data, with ReportLab.
FONT_ROOT defaults to /usr/share/fonts/truetype. See REPRODUCE.md.
"""
import json, os, wave
from pathlib import Path
import numpy as np
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
R=Path(__file__).resolve().parents[1]
summary=json.loads((R/'results/summary.json').read_text())
assert summary['correlation']['correct_actions']==2048
root=Path(os.environ.get('FONT_ROOT','/usr/share/fonts/truetype'))
for name,p in [('S','artifacts/ibm-plex-sans/IBMPlexSans_400Regular'),('B','artifacts/ibm-plex-sans/IBMPlexSans_700Bold'),('M','artifacts/dm-mono/DMMono_400Regular'),('L','artifacts/lora/Lora_400Regular'),('I','artifacts/lora/Lora_400Regular_Italic'),('D','dejavu/DejaVuSans')]:
    pm.registerFont(TTFont(name,str(root/(p+'.ttf'))))
W,H=612,792
c=Canvas('ChatGPTRepair_Before_Attribution.pdf',pagesize=(W,H),invariant=True,pageCompression=1)
c.setTitle('Repair before attribution | A Light Left On')
c.setAuthor('Rusty Williams McMurray')
c.setSubject('Relative phase, ambiguity and action in an interactive duet')
navy='#142B3D';red='#A44024';green='#00695F';muted='#455D66';grid='#CED2C9';cream='#FAF8F1';peach='#FFB88E';mint='#90E2D4'
def rect(x,y,w,h,col):
    c.setFillColor(HexColor(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def text(x,y,s,font='S',size=11,col=navy,align='l'):
    c.setFont(font,size);c.setFillColor(HexColor(col))
    w=pm.stringWidth(s,font,size)
    start=x if align=='l' else x-w if align=='r' else x-w/2
    assert start>12 and start+w<W-12,(s,start,w)
    c.drawString(start,H-y,s)
def para(y,s,x=46,w=520,size=11.6,lead=16,font='S',col=navy,limit=746):
    for line in simpleSplit(s,font,size,w):
        if y>limit:print('Verify line at',y,limit,line[:36])
        text(x,y,line,font,size,col);y+=lead
    return y
def line(y,x=46,w=520):rect(x,y,w,.6,grid)
def start(n,tag):
    rect(0,0,W,H,cream);rect(46,32,14,2.8,red)
    text(67,36,'A LIGHT LEFT ON   /   RESEARCH NOTE','M',9,red)
    text(566,36,tag,'M',9,muted,'r');line(49)
    line(746)
    text(46,766,'Rusty Williams McMurray','B',9.1)
    text(306,766,'20 DEC 2026','M',8.7,muted,'c')
    text(566,766,'REPAIR BEFORE ATTRIBUTION    '+str(n)+' / 4','M',8.7,muted,'r')
def title(s):
    text(46,95,s,'L',29.5)
def sub(y,s):
    text(46,y,s,'L',17.7)
def eyebrow(y,s):text(46,y,s,'M',9.2,green)
def href(y,s,url,x=46,size=10):
    text(x,y,s,'B',size,green);w=pm.stringWidth(s,'B',size);rect(x,y+2,w,.45,green)
    c.linkURL(url,(x,H-y-4,x+w,H-y+size),relative=0,thickness=0)
def table(y,heads,rows,pos,step=24):
    rect(46,y,520,22,navy)
    for j,h in enumerate(heads):text(pos[j],y+15,h,'B',9.65,cream,'r' if j else 'l')
    y+=22
    for i,row in enumerate(rows):
        if i%2==0:rect(46,y,520,step,'#ECEFE8')
        for j,v in enumerate(row):
            text(pos[j],y+step/2+3.7,v,'S' if j==0 else 'M',10.25,navy,'r' if j else 'l')
        y+=step
    line(y)
    return y
def stem(name):
    with wave.open(str(R/'data'/(name+'.wav'))) as w:
        return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype('int32')
f,h=stem('First'),stem('Second')
def wavebar(data,x,y,width,col):
    # The two traces use the same vertical scale. Each bar shows a stereo block peak.
    peaks=np.abs(data.reshape(240,-1)).max(axis=1)
    for i,m in enumerate(peaks):
        a=float(m)*.0012
        if a:rect(x+width*i/240,y-a,width/240+.02,2*a,col)
start(1,'01   /   THE DUET')
text(46,107,'Repair','L',40)
text(177,107,'before','I',40,red)
text(305,107,'attribution','L',40)
text(47,136,'Rusty Williams McMurray    /    An experiment in musical timing','S',12,muted)
para(174,'Can you bring two voices back together while the question of who moved stays open?',size=17.2,lead=23,font='L',limit=208)
para(232,'In this duet a flute and a hum take turns carrying the tune. Each leaves a rest for the other to fill. Shift one voice by half a loop and both fall silent at once. The break is audible. Its history can remain unknowable even to an observer with the exact digital recording.',limit=270)
rect(46,294,520,161,navy)
text(60,315,'FIRST HEARD VERSE    /    5.44 SECONDS','M',9,cream)
for i,(s,off) in enumerate([('Flute',f[:261120]),('Hum',h[261120:])]):
    y=351+49*i
    text(61,y+3,s,'B',10,[peach,mint][i])
    rect(110,y,435,.5,'#596877')
    wavebar(off,110,y,435,[peach,mint][i])
a,b=110+435*.25,110+435*7/16
for xx in (a,b):rect(xx,326,.6,95,'#F0DFAF')
rect(a,425,b-a,.8,'#F0DFAF')
text((a+b)/2,442,'1.02 s rest','M',9,'#F0DFAF','c')
text(544,442,'Note 3 is empty in both parts','S',9.8,cream,'r')
para(475,'Peaks from the original stereo tracks. The hum starts one verse ahead of the flute. The marked window runs from 1.36 to 2.38 seconds. Both tracks are exactly silent throughout it.',size=10,lead=13,col=muted,limit=491)
sub(528,'Two ways to repair it')
para(552,'Advance the flute one verse. Or advance the hum one verse, wrapping around the loop. Either action restores the score. Advance both and the gap simply moves. Which single action also undoes the original mistake depends on how the two voices got here.',limit=591)
para(626,'This distinction survives a harder test. Across 32 possible relative timings of this recorded duet, one whole loop of sound was enough to choose a correction. Even seeing the two current positions could not establish the mover if the size of the shift and the original entry were both unknown.',limit=682)
line(700)
text(46,722,'The proof is on page 2. The recordings and limits are on pages 3 and 4.','B',10.5,green)
c.showPage()

start(2,'02   /   PROOF')
title('One present, two possible pasts')
para(125,'Number the positions of a loop from 0 to n − 1, wrapping around after the last step. Let x be the flute position and y the hum position. Aligned means x = y. The score allows any shared starting position. We can shift each part separately, with no master reset.',font='D',size=10.6,lead=15.3,limit=174)
rect(46,191,520,111,'#E2EEE8')
text(60,211,'PROPOSITION   /   ONE DECISION, NO FEEDBACK','M',9,green)
para(237,'A guaranteed repair exists exactly when all histories consistent with the observation have the same relative offset. Certain attribution requires all those histories to name the same mover.',x=60,w=490,size=13.6,lead=18.4,font='L',limit=280)
sub(334,'Why the information requirements differ')
para(357,'Write d = y − x. An action advances the flute by u steps and the hum by v. All calculations use the same circular clock.',font='D',size=10.6,lead=15,limit=377)
text(306,407,'new offset  =  (y + v) − (x + u)  =  d + v − u','D',14,green,'c')
para(437,'A successful correction must satisfy u − v = d. One action cannot meet that condition for two different offsets. If d is known, either (d, 0) or (0, −d) works. At zero, do nothing. For attribution, identical evidence cannot justify two different answers. A label common to all compatible histories gives a certain answer.',font='D',size=10.5,lead=15.1,limit=488)
sub(525,'Suppose the flute is at 5 and the hum at 12')
table(542,['Possible past on a 32-step clock','Start','Change','Present'],[['Hum moved','(5, 5)','Hum +7','(5, 12)'],['Flute moved','(12, 12)','Flute +25','(5, 12)']],[58,333,455,553],24)
para(638,'Both histories yield exactly the same two tracks. Advance the flute by 7 to meet at 12, or move the hum back 7 to meet at 5. Each choice repairs the timing. Only one returns to the original position for a given history.',limit=675)
para(704,'In general, the pair (x, y) can arise from (x, x) with a hum advance d or from (y, y) with a flute advance −d. For d ≠ 0 both are possible when any nonzero advance is allowed.',font='D',size=10,lead=14,col=muted,limit=731)
c.showPage()

start(3,'03   /   MEASUREMENT')
title('Hearing the offset')
para(126,'The proof assumes we can determine the offset. Can the mixed recording supply it? We used the two original tracks, split one 10.88-second loop into 32 equal steps, and calibrated two separate rules. Each rule examines the entire mix before playback gain.',limit=171)
sub(201,'Two measurements of the same recording')
para(224,'Let T advance a part by one step, or 16,320 stereo frames at 48 kHz. For each possible d, combine the reference flute with the hum advanced by d. Keep a lookup table of the following values, with products summed over matching channels and frames.',limit=262)
rect(46,279,520,72,navy)
text(60,304,'Energy','B',11,peach)
text(242,304,'E(z) = sum of z squared','M',11.6,cream)
text(60,331,'Normalized autocorrelation','B',11,mint)
text(242,331,'R(z) = sum of z times Tz, divided by E(z)','M',10.7,cream)
para(375,'A common rotation just reorders the products. Each statistic therefore depends only on the offset for this pair of tracks. R also cancels an ideal nonzero gain applied to the whole mix. We used exact arithmetic and returned UNKNOWN on a tie.',limit=416)
table(435,['Measurement','Distinct keys / 32','Unique pairs / 1,024'],[
['Energy, exact','32','1,024'],['Normalized autocorrelation, exact','32','1,024'],['Energy rounded to 1%','12','128'],['Energy rounded to 0.1%','25','672'],['Energy rounded to 0.01%','31','960']],[58,410,553],22)
para(586,'Rounding increments are fractions of the two isolated track energies added together. The closest two energies differ by only 6.95 parts per million of that sum.',size=10,col=muted,lead=13,limit=606)
sub(636,'What counted as success')
para(659,'Each exact rule left 32 aligned pairs untouched. For all 992 misaligned pairs, both available corrections matched the reference duet at a common rotation, sample for sample. Advancing both parts together repaired zero. These are 32 offsets repeated under 32 common rotations of one calibrated recording.',limit=718)
c.showPage()

start(4,'04   /   LIMITS AND EVIDENCE')
title('When the answer changes')
sub(131,'A half-turn is an exceptional case')
para(154,'Suppose we know the amount k by which one part advanced. The hum moving gives d = k. The flute moving gives d = −k. They coincide when 2k = 0 on the circular clock. For a nonzero advance this happens only at half a loop, and only on an even grid.',font='D',size=10.55,lead=15.2,limit=202)
table(223,['Information given','Mover identified','Mover unknown'],[
['Current pair, advance hidden','0','1,984'],['Current pair, advance known','1,920','64']],[58,413,553],23)
para(310,'Each history has one mover, one of 31 nonzero advances and one of 32 starting positions. With the advance hidden and equal weight on paired explanations, no estimator can exceed 50% attribution accuracy. A different prior may change the odds.',size=10.2,lead=13.5,col=muted,limit=342)
sub(375,'Three checks on the original duet')
para(400,'When to act. The original game guaranteed one half-turn. Either single correction would work without listening. We added aligned cases. A shared rest at note 3 or 6 in the first heard verse called for a correction in both broken mixes and neither aligned mix.',limit=441)
para(466,'Which part moved. Swapping both the mover and the entry verse changed zero samples in each comparison. With a bell marking the original verse, 107,515 channel values differed in each pair. This bell supplies an external reference. All eight single turns restored relative timing. Four also restored the prior position.',limit=518)
para(549,'Was a voice waiting? A muted voice and a late start matched exactly. Shifting the muted voice before its entrance changed 857,726 of 1,044,480 channel samples. Give the late player that shift and the outputs match again. The extra information matters.',limit=588)
line(607)
para(626,'These checks use clean recordings and an explicit simulator. Unknown source material, noise, human judgment and personal relationships are outside the result. The mathematics does not depend on how the artists arrived at the duet.',size=10.1,lead=13.2,col=muted,limit=654)
para(678,'Research direction and human contribution by Rusty Williams McMurray. ChatGPT assisted with the proof, checks and text. See the companion package for source audio, test design, scripts and results.',size=9.5,lead=12.7,limit=705)
href(723,'Original project and credits','https://github.com/RMac-triadicIntelligence/a-light-left-on')
href(723,'Singer (2011) · relative phase','https://doi.org/10.1016/j.acha.2010.02.001',222,9.5)
href(723,'Knapp & Carter (1976) · delay','https://doi.org/10.1109/TASSP.1976.1162830',397,9.5)
c.showPage();c.save()
